# Jashanb/CogVideoX-2b

## Resumen
CogVideoX-2B es un modelo de generacion texto-a-video de codigo abierto desarrollado por THUDM (Tsinghua University) y derivado del modelo comercial QingYing. Esta version concreta, Jashanb/CogVideoX-2b, es un espejo del repositorio oficial sin modificaciones aparentes, pensado para cargarse con la libreria `diffusers` (pipeline `CogVideoXPipeline`) en plataformas con soporte de reproduccion de video.

El modelo resuelve la generacion de clips cortos de video a partir de prompts de texto en ingles, con enfasis en compatibilidad y bajo coste computacional, por lo que se posiciona como modelo de entrada respecto a CogVideoX-5B. Es relevante ahora porque democratiza la generacion de video en GPU de consumo mediante cuantizacion FP16/INT8 y reduccion de consumo de VRAM.

La arquitectura es un modelo de difusion condicionada por texto (text-to-video) con un componente transformer espaciotemporal tipo DiT y un codificador de texto integrado. La longitud de contexto, los parametros totales exactos y los detalles del dataset no se especifican en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-video con transformer espaciotemporal (DiT); pipeline `CogVideoXPipeline` |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (recomendado), BF16, FP32, FP8, INT8 (torchao); no soporta INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13.8 GB |
| Modalidad | Texto a video |
| Libreria | diffusers |

## Arquitectura y entrenamiento
CogVideoX-2B es un modelo de difusion generativa de video condicionado por prompts de texto. El pipeline se compone de un codificador de texto, un transformer de difusion espaciotemporal y un decoder latente que reconstruye los fotogramas de video. El paper asociado es arXiv:2408.06072, que describe el marco completo de CogVideoX.

No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, de la composicion del dataset, de si se aplicaron tecnicas de alineacion como RLHF o DPO, ni de innovaciones tecnicas especificas del checkpoint.

## Capacidades
- Generacion de video a partir de prompts de texto en ingles.
- Generacion de clips con coherencia espacial y temporal moderada.
- Reproduccion de estilo cinematografico y cinematografia realista segun los ejemplos de la model card.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal de entrada (imagen o audio).
- No se documenta modo de razonamiento explicito.

## Casos de uso
- Prototipado de escenas para estudios de animacion: generar clips cortos a partir de descripciones para previsualizar planos antes de produccion.
- Generacion de contenido para redes sociales: crear clips de varios segundos a partir de prompts para pruebas creativas.
- Storyboarding automatizado: obtener variaciones visuales rapidas de una escena descrita en texto.
- Educacion y divulgacion: ilustrar conceptos con video generado para presentaciones y material didactico.
- Pruebas de concepto en videojuegos: generar clips ambientales de fondo con bajo coste computacional.
- Investigacion en modelos generativos: usar el modelo como baseline de difusion texto-a-video en GPU de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM en inferencia: segun la model card, con el backend SAT en FP16 se requieren 18 GB; con `diffusers` en FP16 se parte de 4 GB (con tecnicas de ahorro de memoria); con INT8 via torchao se reduce aun mas.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el consumo indicado, GPU profesionales como A100/H100 son adecuadas, y GPU de consumo con 16 GB o mas podrian ejecutar FP16.
- Cabe en GPU de consumo: si, con cuantizacion INT8 y bajo condiciones de ahorro de memoria (la model card cita "starting from 4GB" en diffusers FP16).
- Opciones de despliegue: `diffusers` (pipeline `CogVideoXPipeline`) es la libreria oficial; `inference: false` en los metadatos indica que el repo no esta habilitado para inferencia directa en el hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogVideoX-2B (este repo) | No disponible | No disponible | Modelo de entrada, compatible | Apache 2.0 | Hugging Face |
| CogVideoX-5B | No disponible | No disponible | Mayor calidad visual | Apache 2.0 | Hugging Face (THUDM) |
| QingYing (comercial) | No disponible | No disponible | Modelo comercial de THUDM | Comercial | API / plataforma |

CogVideoX-2B se posiciona como el modelo de entrada de la familia CogVideoX, con menor coste de ejecucion y desarrollo secundario que la variante 5B, que ofrece mayor calidad visual y mejores efectos. No se dispone de datos comparativos sobre otros modelos externos en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo entrenado y documentado unicamente para prompts en ingles; el uso en otros idiomas puede degradar la calidad.
- Riesgo de alucinacion visual y generacion de contenido que no coincide con el prompt; la diffusions no garantiza apego semantico.
- Riesgo de sesgos heredados del dataset de entrenamiento, del que no se ha publicado composicion.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a plataformas comerciales para modelos avanzados; verificar terminos si se usa en produccion.
- El repositorio Jashanb/CogVideoX-2b parece un espejo con 0 descargas y 0 likes; se recomienda usar el repositorio oficial THUDM/CogVideoX-2b para produccion.
- No soporta cuantizacion INT4, lo que limita el despliegue en GPU de muy poca memoria.
- No esta habilitado para inferencia directa en el hub (`inference: false`).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Jashanb/CogVideoX-2b
- Repositorio oficial: https://huggingface.co/THUDM/CogVideoX-2b
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/THUDM/CogVideoX-2B-Space
- Codigo fuente: https://github.com/THUDM/CogVideo
- Paper: https://arxiv.org/pdf/2408.06072
- Version en chino del README: https://huggingface.co/THUDM/CogVideoX-2b/blob/main/README_zh.md
- Plataforma comercial QingYing: https://chatglm.cn/video?lang=en?fr=osm_cogvideo
- Plataforma API: https://open.bigmodel.cn/?utm_campaign=open&_channel_track_key=OWTVNma9
