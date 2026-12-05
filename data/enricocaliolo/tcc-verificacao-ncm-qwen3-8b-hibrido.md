# enricocaliolo/tcc-verificacao-ncm-qwen3-8b-hibrido

## Resumen

El modelo `tcc-verificacao-ncm-qwen3-8b-hibrido` es un adaptador LoRA (entrenado con QLoRA y SFT mediante TRL) publicado por el usuario enricocaliolo sobre el modelo base Qwen/Qwen3-8B. Se distribuye como un repositorio PEFT de aproximadamente 0,8 GB, lo que corresponde unicamente a los pesos del adaptador y no a los pesos completos del modelo base. El nombre sugiere un ajuste fino orientado a una tarea de "verificacao" (verificacion) relacionada con la NCM (Nomenclatura Comun del Mercosur), aunque la model card no documenta el dataset ni el objetivo concreto del entrenamiento.

La relevancia de esta publicacion es limitada: cuenta con cero descargas y cero likes en el momento de la consulta, no declara licencia efectiva (el campo `licence: license` es un marcador sin contenido) y la model card es practicamente la plantilla por defecto que genera TRL. No incluye informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni limitaciones.

Al estar construido sobre Qwen3-8B, hereda las capacidades del modelo base (generacion de texto, razonamiento, codigo, soporte multilingue y modo de razonamiento con etiquetas think), pero cualquier evaluacion especifica del adaptador no esta disponible. Se debe tratar como un experimento de ajuste fino sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) con adaptador LoRA/QLoRA |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-8B con 8 mil millones (aproximado, segun denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | Entrenamiento QLoRA (cuantizacion del base durante el entrenamiento); cuantizaciones de inferencia no documentadas |
| Idiomas soportados | No disponible |
| Licencia | No disponible (el campo `licence: license` no especifica terminos) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-8B, un transformer decoder-only de la familia Qwen3. El ajuste se realizo con SFT (supervised fine-tuning) usando la libreria TRL 1.9.2 y PEFT 0.20.0, con PyTorch 2.5.1, Transformers 5.14.1, Datasets 5.0.1 y Tokenizers 0.22.2. El nombre del modelo (`qlora`) indica que se empleo QLoRA, es decir, cuantizacion del modelo base durante el entrenamiento con adaptadores de bajo rango, lo que reduce los requisitos de memoria.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, el rango del adaptador, la tasa de aprendizaje ni si hubo etapas posteriores de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio ajuste supervisado. La informacion disponible es insuficiente para reproducir el entrenamiento.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3-8B.
- Razonamiento y modo de pensamiento del modelo base (etiquetas think), segun la familia Qwen3.
- Generacion de codigo y matematicas, en la medida en que lo soporte el base.
- Soporte multilingue heredado del base (no verificado en el adaptador).
- Posible soporte de tool calling y uso como agente, heredado del base (no documentado para el adaptador).
- Capacidad especifica de "verificacion NCM" sugerida por el nombre, sin documentacion ni evaluacion publica.

## Casos de uso

- Prototipado de verificacion aduanera: usar el adaptador para clasificar o validar descripciones de productos frente a codigos NCM en un entorno de prueba, asumiendo que el ajuste se realizo para esa tarea y validando manualmente las salidas.
- Experimentacion academica con QLoRA: servir como ejemplo de adaptador PEFT sobre Qwen3-8B para estudiar tecnicas de ajuste eficiente en memoria.
- Base para comparativas de adaptadores: emplearlo como referencia en estudios sobre el efecto de SFT en tareas de dominio administrativo.
- Generacion asistida de borradores: producir textos preliminares en un dominio aduanero que luego revise un especialista humano.
- Integracion en pipelines de transformers: cargar el adaptador mediante PEFT y `transformers` para pruebas de inferencia en notebooks o scripts.
- Fine-tuning incremental: partir de este adaptador para continuar el entrenamiento con datos propios, dado su formato PEFT estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa unos 0,8 GB; el modelo base Qwen3-8B requiere aproximadamente 16 GB en FP16/BF16 y en torno a 5-6 GB en cuantizacion de 4 bits (estimacion orientativa, no verificada para este adaptador).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) suficiente para FP16 en contextos moderados.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090/4090) en FP16; en 8-12 GB mediante cuantizacion del base.
- Despliegue: `transformers` + PEFT para cargar el adaptador; vLLM, llama.cpp u Ollama requeririan fusionar el adaptador con el base o soporte especifico de LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tcc-verificacao-ncm-qwen3-8b-hibrido (este) | Adaptador sobre 8B | No disponible | No disponible | HF, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B | No disponible en la informacion | No disponible en la informacion | HF, ampliamente usado |
| Otros adaptadores LoRA sobre Qwen3-8B | Variable | Heredado del base | Variable | HF, comunidad |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- Sin evaluacion publica: no hay benchmarks ni validacion de la tarea objetivo.
- Licencia ambigua: el campo de licencia no especifica terminos, lo que impide confirmar el uso comercial.
- Model card incompleta: faltan datos de entrenamiento, dataset, hiperparametros y limitaciones.
- Riesgo de alucinacion: inherente al modelo base y no mitigado de forma documentada.
- Sesgos: desconocidos; no se documenta ninguna evaluacion de sesgo.
- Idiomas: no se declaran idiomas soportados para el adaptador.
- Trazabilidad: cero descargas y cero likes reducen la evidencia de uso real o validacion por la comunidad.
- Uso en produccion: no recomendable sin una evaluacion propia exhaustiva y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/enricocaliolo/tcc-verificacao-ncm-qwen3-8b-hibrido
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- TRL: https://github.com/huggingface/trl
