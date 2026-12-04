# kyleab/reax-g2-w3oD

## Resumen

reax-g2-w3oD es un modelo de lenguaje publicado por el usuario kyleab en Hugging Face bajo licencia Apache 2.0. El nombre y las etiquetas del repositorio sugieren que se trata de un derivado o variante de la familia Gemma (la etiqueta `gemma4` aparece de forma explícita), aunque no se especifica qué componente concreto de esa familia sirve de base ni qué modificaciones se han aplicado. El modelo está empaquetado en formato safetensors y ocupa 62,6 GB en el repositorio.

El dato más fiable disponible es el recuento de parámetros extraído de los tensores safetensors: 31.273.088.876 parámetros, es decir, aproximadamente 31,3 mil millones. Este tamaño lo sitúa en la franja de los modelos densos de gran escala, comparable a Gemma 2 27B o Qwen2.5 32B, y condiciona de forma directa los requisitos de hardware para su despliegue.

La relevancia práctica del modelo es limitada por el momento: cuenta con 5 descargas, ningún "like", no tiene pipeline declarado y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. La model card pública no aporta información sobre arquitectura interna, datos de entrenamiento, idiomas o rendimiento, de modo que esta ficha se limita a documentar lo verificable y marca el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere base de la familia Gemma) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no hay indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos verificables: tamano del repositorio 62,6 GB, acceso restringido (gated), creado el 2026-12-01, sin pipeline declarado.

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. La etiqueta `gemma4` apunta a que deriva de un modelo de la familia Gemma de Google, y las etiquetas `reax` y el sufijo `g2-w3oD` sugieren algun tipo de intervencion o versionado propio del autor, pero no se detalla en que consiste (fine-tuning, merge, poda, destilacion u otra tecnica).

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares. El unico dato estructural firme es el recuento de parametros (31,3 B) obtenido de los tensores, que es coherente con un transformer denso de gran escala, aunque esta afirmacion no puede confirmarse sin la model card tecnica.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de ~31 B, pero no documentada en la informacion disponible.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

No se debe asumir ninguna capacidad concreta sin consultar la model card o probar el modelo directamente.

## Casos de uso

Dado que no se documentan capacidades especificas, los casos de uso son los genericos para un modelo denso de ~31 B, siempre sujetos a validacion empirica:

- Evaluacion comparativa de variantes: usar reax-g2-w3oD como punto de comparacion frente al modelo base Gemma del que deriva, midiendo diferencias en tareas estandar (perplejidad, MMLU, GSM8K) para determinar si la intervencion del autor aporta mejoras.
- Fine-tuning especifico de dominio: al ser Apache 2.0 y tener 31,3 B de parametros, es candidato para ajuste supervisado en dominios verticales (legal, medico, financiero) con LoRA o QLoRA sobre GPUs de 80 GB.
- Generacion de texto largo en local: si el contexto resulta ser amplio, podria emplearse para resumir documentos extensos, aunque este extremo requiere verificacion.
- Investigacion sobre tecnicas de merge y poda: el nombre sugiere una variante derivada; sirve como objeto de estudio para reproducir o auditar el proceso aplicado.
- Despliegue en infraestructura propia con vLLM o TGI: el formato safetensors es compatible con los servidores de inferencia habituales, lo que facilita su integracion en pipelines internos.
- Base para destilacion: por su tamano, puede actuar como profesor para destilar capacidades hacia modelos mas pequenos desplegables en produccion.
- Experimentacion academica: util para estudiar el comportamiento de modelos de ~30 B bajo licencia permisiva en entornos controlados.

En todos los casos, la ausencia de benchmarks publicados obliga a realizar una evaluacion propia antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se necesitan 70-80 GB.
- VRAM estimada en cuantizacion de 8 bits: ~32 GB.
- VRAM estimada en cuantizacion de 4 bits: ~16-18 GB, aunque la calidad puede degradarse y no hay validacion publicada.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precision completa; dos RTX 4090 (24 GB cada una) con tensor parallelism para BF16; una sola RTX 4090 solo con cuantizacion agresiva.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion a 4 bits; no en BF16 con una sola tarjeta de consumo.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion). El formato safetensors nativo encaja con vLLM y TGI.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

Nota: al estar el acceso restringido, es necesario solicitar permiso en Hugging Face antes de descargar los 62,6 GB del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| reax-g2-w3oD | ~31,3 B | no disponible | Apache 2.0 | Gated en HF |
| Gemma 2 27B | 27 B | 8K (128K en variantes) | Gemma license | Publico en HF |
| Qwen2.5 32B | 32,5 B | 128K | Apache 2.0 | Publico en HF |
| Mistral Small 24B | 24 B | 128K | Apache 2.0 | Publico en HF |

La comparacion se limita a parametros y licencia porque no hay datos de rendimiento publicados para reax-g2-w3oD. Frente a Qwen2.5 32B y Mistral Small 24B, que ofrecen contextos de 128K documentados, reax-g2-w3oD no declara contexto, lo que supone una desventaja informativa clara. Frente a Gemma 2 27B, la licencia Apache 2.0 es mas permisiva que la licencia Gemma, lo que puede ser un punto a favor para uso comercial.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay informacion sobre arquitectura, datos, sesgos o evaluaciones, lo que impide una validacion rigurosa.
- Riesgo de alucinacion: desconocido, pero inherente a cualquier modelo de lenguaje; sin benchmarks no puede acotarse.
- Sesgos conocidos: no documentados; si deriva de Gemma, heredara los sesgos del modelo base, no auditados aqui.
- Idiomas: no se declaran; no debe asumirse un soporte multilingue amplio.
- Contexto: no declarado; planificar el despliegue asumiendo ventanas conservadoras hasta verificarlo.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated obliga a aceptar condiciones adicionales en Hugging Face que pueden imponer restricciones propias.
- Reputacion del autor: 5 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; tratarlo como experimental.
- Fecha de creacion futura (2026-12-01): conviene verificar la autenticidad y procedencia de los pesos antes de usarlos en entornos sensibles.
- Formato: solo safetensors; no hay GGUF ni cuantizaciones oficiales publicadas, por lo que habria que generarlas.

## Enlaces

- Hugging Face: https://huggingface.co/kyleab/reax-g2-w3oD
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
