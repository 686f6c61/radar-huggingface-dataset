# adhithyan15/neural-vm-165

## Resumen

neural-vm-165 es un regresor afín de una entrada y una salida publicado por adhithyan15 el 31 de diciembre de 2026. No es un modelo de lenguajes natural: aproxima la función sintética `y = 1.625 * x + 0.125` dentro de la suite de pruebas Neural Graph VM del proyecto `coding-adventures`, aceptando un escalar numérico finito `x` y devolviendo una estimación escalar `ŷ`.

El modelo aprende exactamente los dos coeficientes de la recta: `ŷ = 1.6250000000013052 * x + 0.1250000000081831`. El error absoluto medio en cuatro entradas sintéticas de validación es 8,18317636e-12, frente a 1,625 de la línea base de la media constante de entrenamiento. Su relevancia es acotada y puramente instrumental: sirve como prueba mínima, reproducible y determinista de la cadena de herramientas de compilación de grafos, acumulación de gradientes, SGD y serialización de estado de Neural VM; no tiene aplicación como modelo de propósito general.

El repositorio pesa 0,0 GB y contiene dos coeficientes numéricos en SafeTensors F64. El alcance del recuento de parámetros no está verificado y no se dispone de integración con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | regresor afín escalar (una entrada, una salida), expresado como grafo Neural VM |
| Parametros totales | dos coeficientes numéricos (peso y sesgo); alcance del recuento sin verificar |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; acepta hasta 64 escalares finitos por invocación |
| Tipos de cuantizacion | no disponible; los pesos se serializan en F64 SafeTensors |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (F64) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo neuronal con capas: es un grafo mínimo compilado por Neural VM que implementa una transformación afín `ŷ = weight * x + bias` con dos parámetros escalares. El entrenamiento se ejecutó en Python 3.12 sobre interfaces públicas de Neural VM: compilación del grafo escalar, creación del estado de parámetros y del optimizador, y envío de las filas de entrenamiento en su orden exacto con un identificador de secuencia fijo y un cursor de muestras basado en cero.

Se realizaron 200 actualizaciones con SGD y tasa de aprendizaje 0,05, evaluando en cada paso la predicción previa a la actualización y el error cuadrático, acumulando gradientes y aplicando una única actualización por paso. La restauración del checkpoint en el paso 140 con repetición de las filas restantes reprodujo el estado final serializado de la VM, y la salida forward congelada coincidió con el cálculo escalar con un error absoluto inferior a 1e-12.

## Capacidades

- Regresión escalar de una entrada y una salida para la función sintética `1.625 * x + 0.125`.
- Cálculo de `y = weight * x + bias` en aritmética de punto flotante de doble precisión.
- Procesamiento por lotes de hasta 64 escalares finitos por invocación.
- Reproducción determinista del estado: el checkpoint del paso 140 reejecutado reproduce la salida final.
- Sin generación de texto, razonamiento, código, visión, audio ni capacidades multilingües.
- Sin soporte de tool calling, function calling ni razonamiento multi-paso.
- Inferencia mediante aritmética escalar directa en el script de ejemplo; integración con Transformers no probada.

## Casos de uso

- Prueba de regresión numérica de una cadena de herramientas de entrenamiento: se ejecuta el entrenamiento desde cero y se compara el error absoluto final con el umbral de 1e-12 para detectar fallos en la acumulación de gradientes o en el SGD.
- Verificación de serialización de pesos: se carga el SafeTensors F64 y se comprueba que los dos coeficientes coinciden con la ecuación aprendida dentro de 1e-12.
- Comprobación de reproducibilidad de checkpoints: se restaura el estado en el paso 140, se reproducen las filas restantes y se valida que el estado final es idéntico al serializado.
- Integración continua del motor Neural VM: actúa como caso de humo (smoke test) de compilación de grafos y de contrato de cursor de muestras en cada commit.
- Conformidad de envoltorios en otros lenguajes: sirve para validar que un wrapper expone una API equivalente de grafo, entrenamiento y estado que preserva el contrato numérico.
- Comparación con líneas base triviales: la MAE de 8,18e-12 frente a 1,625 de la media constante permite calibrar métricas de evaluación en pipelines de regresión sintética.
- Depuración de errores de precisión: los valores esperados conocidos permiten aislar pérdidas de exactitud en conversiones F64 o en operaciones del grafo.

## Benchmarks y rendimiento

| Metrica | neural-vm-165 | Linea base (media constante) |
|---|---|---|
| MAE en 4 entradas de validación sintéticas | 8,18317636e-12 | 1,625 |
| Error absoluto forward frente a cálculo escalar | inferior a 1e-12 | no aplica |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K ni equivalentes) en la información disponible, y no corresponden a un modelo de este tipo.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; los pesos son dos escalares F64. No se infiere tamaño de pesos ni VRAM a partir del recuento de parámetros no verificado.
- GPU recomendadas: ninguna; el modelo funciona plenamente en CPU.
- Cabe en cualquier GPU de consumo y también en entornos sin GPU.
- Opciones de despliegue: script Python con la dependencia fijada en `requirements.txt` (`python -I -B predict.py ...`); no hay integración probada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos. El coste por invocación es el de hasta 64 operaciones escalares.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neural-vm-165 | regresor afín escalar | 2 coeficientes | no aplica (hasta 64 escalares por lote) | MAE 8,18e-12 en validación sintética | MIT | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada modelos comparables de la misma categoría (artefactos de la suite Neural Graph VM de `coding-adventures`).

## Limitaciones y advertencias

- Dominio restringido: solo aproxima una recta; no extrapola a distribuciones distintas ni a datos reales.
- El rendimiento en despliegue y la transferencia a observaciones reales no están medidos, según la propia model card.
- Las entradas deben ser escalares numéricos finitos; se admiten como máximo 64 por invocación.
- Riesgo de alucinación no aplicable al no generar texto; el riesgo es de uso indebido fuera de su dominio sintético.
- Sin idiomas, contexto textual ni capacidades de tool calling.
- No hay integración probada con la librería Transformers; el ejemplo usa aritmética escalar directa.
- Solo se evaluó con Python 3.12; otros envoltorios quedaron fuera de la evaluación.
- El alcance del recuento de parámetros no está verificado y el repositorio informa de 0,0 GB.
- Licencia MIT: permite uso comercial y modificación con atribución; consúltese el fichero `LICENSE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/adhithyan15/neural-vm-165
- Dataset emparejado: https://huggingface.co/datasets/adhithyan15/neural-vm-165/tree/8372c901b17d4ea8f0c96add2a1210bffd7f785f
- Código fuente (coding-adventures, commit 75d5b596eed6c4536eb0dde0c5e4b1456846c0b9): https://github.com/adhithyan15/coding-adventures/tree/75d5b596eed6c4536eb0dde0c5e4b1456846c0b9
