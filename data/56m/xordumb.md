# 56m/XorDumb

## Resumen

XorDumb es un modelo educativo publicado por el usuario 56m en Hugging Face que implementa una red neuronal multicapa (MLP) de arquitectura 2→4(ReLU)→1, es decir, 17 parámetros entrenables, para resolver la función lógica XOR. Su singularidad no reside en la tarea, trivial, sino en el formato de almacenamiento: los pesos se codifican en un formato personalizado denominado FP32768, con mantisa de 32.736 bits (aproximadamente 9.850 dígitos decimales), que safetensors no soporta de forma nativa.

Para sortear esa limitación, cada parámetro se descompone en tres tensores (`sign` en int8, `exp` en int64 y `mant` en int32 con 2.046 limbos de 16 bits). El repositorio ocupa 0,0 GB y los metadatos del Hub reportan 34.814 parámetros de pesos completos, aunque la model card detalla 17 parámetros lógicos. No tiene pipeline declarado, no acumula descargas ni likes y se publicó el 24 de diciembre de 2026 bajo licencia MIT.

Su relevancia es exclusivamente didáctica y experimental: sirve como demostración reproducible de precisión arbitraria en el ecosistema safetensors y de cómo descomponer tipos numéricos no estándar sin romper la compatibilidad con el formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2→4 (activación ReLU) → 1 |
| Parametros totales | 17 parámetros lógicos (34.814 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica en el sentido habitual; codificación FP32768 con 2.046 limbos de 16 bits por parámetro |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con dtype personalizado (tensores `sign`, `exp`, `mant` por parámetro) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa mínimo: dos entradas, una capa oculta de cuatro neuronas con activación ReLU y una neurona de salida lineal. Los parámetros son `W1` (4×2), `b1` (4,), `W2` (4,) y `b2` escalar. La reconstrucción numérica de cada peso sigue la fórmula x = (−1)^sign · (Σ mant[i]·B^i) · B^(exp−(L−1)), con B = 65536 (`base_bits=16`) y L = 2046 limbos.

La innovación técnica es el formato FP32768: en lugar de depender de un tipo nativo inexistente en safetensors, el autor serializa la mantisa como un array de limbos int32 y guarda signo y exponente por separado. La model card indica que el modelo fue entrenado con precisión equivalente a FP32768 y que la inferencia puede hacerse en CPU con Python `Decimal` configurado a 10.000 dígitos de precisión, o bien truncando los limbos superiores para convertir rápidamente a `float`. No se detallan el conjunto de datos, el número de tokens, ni si hubo RLHF o DPO, ya que no aplica a este tipo de artefacto.

## Capacidades

- Cálculo de la función XOR sobre entradas binarias (0,0), (0,1), (1,0) y (1,1).
- Inferencia exacta en CPU mediante aritmética `Decimal` de alta precisión.
- Compatibilidad con el ecosistema safetensors y Hugging Face Hub vía `safetensors.numpy` o `safetensors.torch`.
- Decodificación a `float` truncando limbos superiores para una carga más rápida.
- Uso puramente educativo como referencia de formatos numéricos personalizados.
- No dispone de generación de texto, tool calling, agentes, multilingüismo ni capacidades multimodales.

## Casos de uso

- Docencia sobre formatos numéricos: el modelo sirve como ejemplo mínimo reproducible para explicar cómo se representa precisión arbitraria en tensores y cómo serializar tipos no soportados por safetensors.
- Pruebas de interoperabilidad: validar que las herramientas de carga de safetensors (Python, Rust, JS) gestionan correctamente tensores con dtypes personalizados y metadatos complejos.
- Verificación de aritmética de precisión arbitraria: el script de la model card permite comprobar que la reconstrucción `sign/exp/mant` recupera exactamente el valor almacenado en `Decimal` con 10.000 dígitos.
- Benchmark de rendimiento de `Decimal`: medir el coste de la decodificación de 2.046 limbos por parámetro frente a la conversión directa a `float`, útil para evaluar bibliotecas de big-integer.
- Material de clase sobre redes neuronales mínimas: XOR con un MLP de 17 parámetros es el ejemplo canónico de una función no linealmente separable, y este repositorio añade el ingrediente de precisión extremada.
- Investigación sobre representaciones de pesos: analizar si la ganancia de precisión afecta al entrenamiento o si el modelo converge igual en `float32` y en FP32768 en un problema trivial como XOR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente muestra una salida de ejemplo de predicciones XOR en `Decimal` con la precisión activada; no se reportan métricas cuantitativas (accuracy, loss, tiempo de inferencia) ni comparaciones.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo cabe en RAM en cualquier máquina, ya que el repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica; la inferencia de referencia se ejecuta en CPU con Python y `Decimal`.
- GPU de consumo: el modelo cabe en cualquier GPU y en CPUs convencionales; no requiere aceleración.
- Opciones de despliegue: carga directa con `safetensors` en Python (frameworks `numpy` o `torch`); no hay integración con vLLM, llama.cpp ni Ollama, y no se han publicado pesos en GGUF.
- Latencia y throughput: no disponibles; el coste dominante es la decodificación de 2.046 limbos por parámetro con `Decimal` (configurar `getcontext().prec = 10000`).

## Comparativa con modelos similares

No se conoce una colección directa de modelos comparables publicados con este propósito. A modo de referencia contextual, se muestra una comparación con alternativas educativas o de juguete que cubren la misma tarea XOR, aunque ninguna replica el formato FP32768:

| Modelo | Tarea | Parámetros | Precisión | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 56m/XorDumb | XOR 2→1 | 17 (34.814 en metadatos) | FP32768 (32.736 bits mantisa) | Safetensors con dtype personalizado | MIT | Hugging Face, 0 descargas |
| MLP XOR en float32 (ejemplos típicos) | XOR 2→1 | 17 | FP32 | PyTorch / safetensors estándar | Variable | Repositorios académicos |
| Perceptrón simple | XOR (no aprende) | 3 | FP32 | Variable | Variable | Libros y tutoriales |

La ventaja diferencial de XorDumb frente a alternativas float32 es la precisión y el diseño de codificación; su desventaja es la ausencia de utilidad práctica fuera del ámbito educativo y la falta de ecosistema de despliegue.

## Limitaciones y advertencias

- El modelo resuelve exclusivamente XOR sobre dos entradas binarias; no sirve para generar texto, código ni cualquier tarea general.
- Los metadatos del Hub reportan 34.814 parámetros frente a los 17 lógicos del README; esa discrepancia puede confundir a herramientas automáticas que lean `safetensors` y filtren por número de parámetros.
- La inferencia con `Decimal` es lenta por definición; para uso realista hay que truncar a `float` o reducir limbos, lo que anula la motivación del formato.
- No hay información sobre el proceso de entrenamiento (epochs, learning rate, precisión efectiva durante el ajuste), lo que impide reproducirlo.
- No se especifican idiomas ni dominios de aplicación.
- Licencia MIT permite uso comercial y modificación, pero la utilidad comercial del artefacto es nula.
- La fecha de creación (diciembre de 2026) y la falta de descargas indican que el repositorio no ha pasado por validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/56m/XorDumb
- Model card embebida en la página del repositorio (contiene el script completo de carga e inferencia): https://huggingface.co/56m/XorDumb/blob/main/README.md
- Repositorio de safetensors (formato de pesos): https://github.com/huggingface/safetensors
- Documentación de Hugging Face Hub (cliente Python): https://huggingface.co/docs/huggingface_hub
