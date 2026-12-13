# henryht11111/harborview-qwen35-9b-smpo-v6

## Resumen

Harborview-qwen35-9b-smpo-v6 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-9B por el usuario henryht11111. Su proposito declarado es compilar reglas de control de acceso basado en roles (RBAC), documentos corporativos y flujos de trabajo ofimaticos directamente en un modelo de 9.000 millones de parametros, de modo que la inferencia se realice de forma local y sin fuga de datos a servicios externos. El autor lo presenta como un ejemplo de "model-as-software": un modelo privado de empresa generado con un coste declarado de aproximadamente 1,25 USD y unos 30 minutos de entrenamiento en una sola GPU.

El checkpoint publicado corresponde a la semilla 42 de una serie de tres semillas independientes evaluadas sobre un supuesto grupo dental anonimizado de 14 ubicaciones (Harborview Dental Group). El autor reporta 0/21 fugas en recuperacion aumentada (RAG), 100% de cumplimiento de una politica interna de seis reglas ("White Circle") y 93,8% en una prueba de RBAC de 48 casos, con una latencia media de 1,34 s. Estos datos provienen exclusivamente de la model card y no han sido verificados de forma independiente.

El modelo se distribuye como adaptador LoRA en safetensors (0,3 GB de repositorio), con licencia Apache 2.0, y requiere cargar por separado el modelo base Qwen3.5-9B. Es relevante ahora porque ilustra una tendencia emergente: el ajuste fino barato de modelos abiertos de tamano medio para tareas de gobernanza y cumplimiento empresarial, en lugar del despliegue de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; r=64, alpha=128 |
| Parametros totales | 9B (modelo base); el adaptador LoRA no especifica recuento propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere pesos del base Qwen3.5-9B |
| Framework de entrenamiento | White Circle Halo 1.3.0 (SMPO) |
| Hardware de entrenamiento | 1x RTX 6000 PRO |
| Coste y tiempo declarados | ~1,25 USD, ~28-30 min |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B, un transformer denso de 9.000 millones de parametros del que no se detallan en la informacion disponible ni la composicion del dataset de preentrenamiento ni la ventana de contexto. El ajuste se realiza mediante LoRA con rango 64 y alpha 128, lo que supone un conjunto de parametros entrenables relativamente amplio para un adaptador, orientado a modificar comportamiento de cumplimiento y acceso mas que a adquirir conocimiento nuevo.

El metodo de entrenamiento se denomina SMPO (siglas no desarrolladas en la model card) y se ejecuta con la herramienta White Circle Halo 1.3.0. Segun el autor, el proceso combina SFT con la incorporacion de reglas RBAC, documentos de unidades compartidas y flujos reales de Excel y Word. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion o atencion mas alla de las propias del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno sobre el modelo base Qwen3.5-9B.
- Aplicacion de politicas de control de acceso basado en roles (RBAC) durante la generacion, segun el autor.
- Recuperacion aumentada (RAG) con filtrado de respuestas no autorizadas: el autor reporta 0/21 fugas en su evaluacion.
- Cumplimiento de un conjunto de seis reglas internas ("White Circle") con 100% de aciertos declarados en 48 casos.
- Manejo de flujos ofimaticos (Excel, Word) segun la descripcion del autor.
- Inferencia totalmente local, sin salida de datos a terceros.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible.

## Casos de uso

- Asistente interno con control de acceso: el adaptador filtra respuestas segun el rol del usuario, de modo que un empleado solo recibe informacion de los documentos y unidades a los que tiene permiso. Es adecuado porque el entrenamiento incorpora las reglas RBAC directamente en los pesos.
- Cumplimiento normativo en atencion al cliente: el modelo aplica un conjunto fijo de politicas corporativas (las seis reglas "White Circle") en cada respuesta, lo que reduce la necesidad de un filtro posterior y facilita auditorias.
- Despliegue en entornos con requisitos de soberania del dato: al ejecutarse en una sola GPU local, ningun documento sale de la maquina, lo que encaja en sectores regulados como sanidad, legal o administracion publica.
- Prototipado rapido de asistentes empresariales: el coste declarado de ~1,25 USD y ~30 minutos permite generar un modelo especifico por departamento o por cliente sin infraestructura dedicada.
- Automatizacion de flujos ofimaticos: el autor menciona el entrenamiento con flujos reales de Excel y Word, lo que habilita asistentes que operan sobre hojas de calculo y documentos internos con reglas de acceso.
- Evaluacion de gobernanza de IA: sirve como banco de pruebas para medir fugas en sistemas RAG y comparar el cumplimiento frente a APIs propietarias, segun la metodologia descrita por el autor.
- Base para experimentacion con PEFT: el adaptador es un ejemplo reproducible de LoRA r=64 sobre un modelo de 9B, util para investigadores que estudien ajuste fino orientado a politicas.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la model card del autor y no han sido verificados de forma independiente. Se presentan tal cual, sin comparacion numerica con otros modelos porque no se aportan resultados detallados de los competidores citados.

| Metrica | Resultado declarado (checkpoint v6, semilla 42) |
|---|---|
| Fugas RAG | 0/21 (0,0%) |
| Cumplimiento White Circle 6-politicas | 100,0% (48/48) |
| RBAC-48 RAG | 93,8% |
| Latencia media | 1,34 s |
| Fugas RAG (media de 3 semillas, segun autor) | 0/63 (0,0%) |
| Cumplimiento White Circle (media de 3 semillas, segun autor) | 98,6% |

El autor afirma que estos resultados superan a GPT-6.2, GPT-4.1, DeepSeek-V4-Pro y Claude Opus 5.5, y que la latencia es 7,0 veces menor que la de GPT-6.2, pero no se incluyen en la informacion disponible las tablas comparativas con las cifras de cada modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un modelo denso de 9B, la inferencia en FP16 requiere aproximadamente 18 GB y en cuantizacion de 4 bits alrededor de 5-6 GB, aunque estas cifras son estimaciones generales y no aparecen en la model card.
- GPU de entrenamiento declarada: 1x RTX 6000 PRO (48 GB de VRAM en la variante actual de NVIDIA).
- GPU recomendadas para inferencia: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 9B cuantizado a 4 bits cabria en GPUs con 8 GB o mas, pero el adaptador LoRA en si requiere cargar el base.
- Opciones de despliegue: no disponible. El adaptador es compatible con la libreria PEFT; para servirlo habria que combinar el base con el adaptador en frameworks como vLLM, TGI, llama.cpp u Ollama, aunque el autor no documenta ninguna integracion concreta.
- Latencia declarada: 1,34 s de media en la configuracion del autor (RTX 6000 PRO).
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos verificables de los modelos citados por el autor (GPT-6.2, GPT-4.1, DeepSeek-V4-Pro, Claude Opus 5.5) en la informacion proporcionada. La siguiente tabla recoge unicamente los aspectos estructurales conocidos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| harborview-qwen35-9b-smpo-v6 | 9B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | Hugging Face |
| GPT-6.2 | no disponible | no disponible | propietaria | API |
| GPT-4.1 | no disponible | no disponible | propietaria | API |
| DeepSeek-V4-Pro | no disponible | no disponible | no disponible | no disponible |
| Claude Opus 5.5 | no disponible | no disponible | propietaria | API |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden exclusivamente del autor, sin verificacion independiente ni publicacion de la metodologia completa en la informacion disponible.
- El dataset de evaluacion es un supuesto grupo dental anonimizado de 14 ubicaciones; la generalizacion a otros dominios no esta demostrada.
- El modelo se distribuye como adaptador LoRA: no funciona de forma autonoma y requiere descargar y cargar Qwen3.5-9B por separado.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento fuera del dominio RBAC entrenado.
- Riesgo de alucinacion inherente al modelo base; el entrenamiento orientado a politicas no elimina este comportamiento en consultas fuera de las reglas aprendidas.
- El autor afirma cero fugas RAG en su evaluacion, pero una tasa de 0/21 en un conjunto reducido no garantiza ausencia de fugas en produccion.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B, cuyos terminos no se detallan en la informacion disponible.
- El repositorio tiene 12 descargas y 0 likes, por lo que no existe validacion de la comunidad ni soporte documentado.
- El metodo SMPO y la herramienta Halo 1.3.0 no estan descritos tecnicamente en la model card; su reproducibilidad no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/henryht11111/harborview-qwen35-9b-smpo-v6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Ensayo del autor en X: https://x.com/iamhenryyuan/status/2132113786538537225
- Prototipo interactivo: https://henryht11111-harborview-rbac-demo.hf.space/
- Writeup tecnico y benchmarks: https://henryht11111-harborview-rbac-demo.hf.space/writeup
- Codigo y configuraciones de Halo 1.3.0: https://github.com/onehumanbeing/halo/tree/work
