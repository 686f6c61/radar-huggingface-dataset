# lylybig8/Marco-Nano-amh-50k-top8-lora-r64

## Resumen

Marco-Nano-amh-50k-top8-lora-r64 es un checkpoint de entrenamiento publicado por el usuario lylybig8 en Hugging Face. Se trata de un adaptador LoRA de rango 64 (r64) aplicado sobre el modelo base lylybig8/Marco-Nano-Base, entrenado presumiblemente sobre un conjunto de datos identificado como "amh-50k" (50.000 ejemplos, probablemente en lengua amárica según la abreviatura) y con una configuración de mezcla de expertos con top-8 enrutamiento activo.

El repositorio se presenta como un volcado de archivos auditados del directorio fuente del modelo, incluyendo pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando están presentes. La model card indica explícitamente que los directorios de checkpoint sin archivos de pesos se conservan tal cual y no deben asumirse reanudables, y que los adaptadores originales pueden conservar rutas de servidor internas que requieren cargar el repositorio Base público correspondiente.

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de capacidades: no hay información publicada sobre arquitectura concreta, número de parámetros, contexto, licencia ni benchmarks. El valor del artefacto es principalmente de trazabilidad y reproducibilidad de un proceso de fine-tuning, no de uso directo en producción sin el modelo base y sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con enrutamiento top-8, según etiquetas del autor; detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Etiqueta "multilingual"; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, rango 64) |
| Modelo base | lylybig8/Marco-Nano-Base |
| Tamano del repositorio | 0,7 GB |
| Tipo de artefacto | Checkpoint de entrenamiento / adaptador LoRA |

## Arquitectura y entrenamiento

La información disponible describe un adaptador LoRA de rango 64 sobre un modelo base denominado Marco-Nano-Base, con etiquetas que indican arquitectura de mezcla de expertos y enrutamiento top-8. El nombre del repositorio sugiere un entrenamiento sobre un conjunto de 50.000 ejemplos ("50k") en lengua amárica ("amh"), aunque esta interpretación no está confirmada por la model card.

El repositorio incluye pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador cuando están presentes, según el manifiesto UPLOAD_MANIFEST.json. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla ninguna innovación técnica en atención, decodificación o enrutamiento más allá de la etiqueta top-8.

## Capacidades

- Generación de texto multilingüe: la etiqueta "multilingual" sugiere cobertura de varios idiomas, sin lista confirmada.
- Especialización potencial en amárico: el sufijo "amh" del nombre apunta a un fine-tuning orientado a esta lengua, no verificado.
- Adaptación mediante LoRA: requiere cargar el modelo base Marco-Nano-Base para su uso efectivo.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Reproducción de experimentos de fine-tuning: el repositorio conserva checkpoints intermedios y estados de entrenador, lo que permite auditar la curva de entrenamiento y comparar configuraciones de LoRA r64 frente a otras variantes.
- Investigación en adaptación de bajo rango sobre MoE: útil para estudiar cómo afecta un adaptador LoRA de rango 64 al enrutamiento top-8 de un modelo de mezcla de expertos.
- Evaluación de transferencia multilingüe: si se confirma la especialización en amárico, sirve como punto de partida para medir degradación en otros idiomas del modelo base.
- Docencia y formación: ejemplo práctico de estructura de repositorio de checkpoint con manifiesto de archivos y metadatos originales preservados.
- Base para nuevos fine-tunings: al ser un adaptador, puede combinarse o continuarse con otros datasets, siempre que se verifique la compatibilidad con el Base.
- Auditoría de linaje de modelos: el índice completo en Multilingual-MoE-historical-files facilita trazar el origen de cada archivo y su correspondencia con el directorio fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el tamaño del modelo base y el número de parámetros.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del base; el adaptador LoRA en sí ocupa 0,7 GB en disco.
- Opciones de despliegue: el adaptador en safetensors puede cargarse con bibliotecas compatibles con PEFT (transformers + peft); vLLM, llama.cpp, Ollama y TGI no están confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma familia Marco-Nano ni adaptadores LoRA públicos sobre el mismo base con los que establecer una comparación fiable de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Falta de información sobre el modelo base: sin conocer parámetros, contexto ni licencia de Marco-Nano-Base, no es posible evaluar su idoneidad.
- Checkpoints posiblemente no reanudables: la propia model card advierte que los directorios sin archivos de pesos se conservan tal cual y no deben asumirse reanudables.
- Rutas de servidor internas en configuraciones de adaptador: pueden romper la carga automática; hay que cargar explícitamente el repositorio Base público.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Cobertura idiomática incierta: la etiqueta "multilingual" no viene acompañada de lista de idiomas ni de evaluaciones por lengua.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- Fecha de creación futura (2026-12-14) en los metadatos: conviene verificar la integridad y procedencia de los archivos antes de usarlos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/lylybig8/Marco-Nano-amh-50k-top8-lora-r64
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio histórico: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
