# EvilScript/Qwen3.6-27B-taboo-wave

## Resumen

EvilScript/Qwen3.6-27B-taboo-wave es un repositorio alojado en Hugging Face por el usuario EvilScript que, por su identificador, sugiere un ajuste fino (fine-tuning) del modelo Qwen3.6 de 27.000 millones de parametros, entrenado con la libreria Unsloth (asi lo indica la etiqueta `unsloth` en los metadatos). El sufijo "taboo-wave" apunta a una personalizacion tematica o de estilo, presumiblemente orientada a contenido sensible o sin filtros, aunque la model card no lo confirma en ningun momento.

La informacion disponible es practicamente nula: la model card es la plantilla generica autogenerada por Hugging Face, sin que el autor haya rellenado ningun campo (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, evaluacion). El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su tamano es de solo 0,5 GB, lo que resulta llamativamente pequeno para un modelo de 27.000 millones de parametros y sugiere que el repositorio podria contener unicamente adaptadores (LoRA) o pesos parciales, o incluso estar incompleto.

Por todo ello, esta ficha debe interpretarse como una descripcion del contenedor y de las inferencias razonables a partir de los metadatos, no como una validacion tecnica del modelo. Cualquier uso en produccion exigiria una inspeccion directa de los archivos del repositorio y una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, por el identificador Qwen3.6) |
| Parametros totales | 27.000 millones (segun el identificador; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye safetensors; no se declaran GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (segun los tags del repositorio) |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura, los datos de entrenamiento, el numero de tokens utilizados ni el proceso de alineacion (RLHF, DPO o similar). El unico dato tecnico fiable es la presencia de la etiqueta `unsloth`, que indica que el ajuste fino se realizo con la libreria Unsloth, orientada a entrenamiento eficiente en memoria mediante tecnicas como LoRA o QLoRA. Esto es coherente con el reducido tamano del repositorio (0,5 GB), que apunta a que se han subido adaptadores en lugar de los pesos completos del modelo base.

El identificador sugiere que el modelo parte de Qwen3.6 de 27.000 millones de parametros, pero no se especifica la variante exacta, ni la composicion del dataset de ajuste, ni si se aplicaron tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones. Todo ello queda como no disponible.

## Capacidades

- Generacion de texto y razonamiento: presumiblemente heredadas del modelo base Qwen3.6, aunque no verificadas en este repositorio.
- Generacion de codigo y matematicas: no confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Estilo o tematica "taboo": el sufijo del identificador sugiere un ajuste orientado a reducir filtros o abordar contenido sensible, pero el autor no lo documenta.

## Casos de uso

- Investigacion sobre ajuste fino con Unsloth: el repositorio puede servir como ejemplo de como se estructura un adaptador entrenado con esta libreria, aunque su escasa documentacion limita su valor didactico.
- Experimentacion controlada en entornos de laboratorio: util para estudiar el efecto de ajustes tematicos sobre el comportamiento de un modelo base, siempre que se inspeccionen antes los pesos.
- Pruebas de robustez y seguridad: un modelo con posible reduccion de filtros puede emplearse para evaluar sistemas de moderacion y defensas frente a contenido sensible.
- Desarrollo de pipelines de inferencia con transformers: al declarar la libreria `transformers`, puede cargarse con el ecosistema estandar si los pesos estan completos.
- Comparacion de tecnicas de personalizacion: permite contrastar el resultado de un ajuste LoRA frente al modelo base en tareas de estilo.
- Docencia sobre riesgos de modelos no documentados: sirve como caso practico de por que conviene verificar licencia, origen y contenido antes de desplegar un modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; para un modelo de 27.000 millones de parametros en precision completa (bf16) se requeririan del orden de 54 GB, y en cuantizacion de 4 bits alrededor de 14-16 GB, pero estos calculos son estimaciones teoricas no confirmadas por el autor.
- GPU recomendadas: no disponible; por tamano, un modelo de este tipo requeriria A100 80 GB o H100 para precision completa, y RTX 4090 (24 GB) solo con cuantizacion agresiva.
- Compatibilidad con GPU de consumo: incierta; dependeria de si el repositorio contiene pesos completos o solo adaptadores.
- Opciones de despliegue: transformers (declarado); vLLM, llama.cpp, Ollama o TGI no estan confirmados y requeririan conversion a los formatos correspondientes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-wave | 27.000 M (segun identificador) | no disponible | no disponible | 0 descargas, 0 likes |
| Qwen3.6-27B (modelo base presumible) | 27.000 M | no disponible en esta ficha | no disponible | oficial en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- La model card es una plantilla autogenerada sin ningun campo rellenado: no hay informacion sobre origen, licencia, datos ni evaluacion.
- El tamano del repositorio (0,5 GB) es incompatible con un modelo de 27.000 millones de parametros completo, lo que sugiere adaptadores o pesos parciales; conviene verificar los archivos antes de cualquier uso.
- La ausencia de licencia explicita impide determinar si el uso comercial esta permitido; por defecto, debe asumirse que no.
- El sufijo "taboo" sugiere un ajuste orientado a reducir filtros de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir evaluacion publicada.
- No hay garantias de soporte multilingue ni de calidad en tareas especificas.
- Cero descargas y cero likes implican ausencia de validacion por parte de la comunidad.
- No apto para produccion sin una auditoria tecnica y de seguridad previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-wave
- Libreria Unsloth (referencia por la etiqueta): https://github.com/unslothai/unsloth
- Paper de estimacion de impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
