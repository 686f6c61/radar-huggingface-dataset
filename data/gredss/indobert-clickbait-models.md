# Gredss/indobert-clickbait-models

## Resumen

IndoBERT Clickbait Models es una coleccion de 15 clasificadores fine-tuned sobre IndoBERT para la deteccion de titulares de noticias con clickbait en indonesio. La desarrolla el usuario Gredss como parte de una tesis sobre la robustez de IndoBERT frente a cambios de dominio y perturbaciones a nivel de palabra. La coleccion combina 3 tamanos de modelo (lite, base y large) con 5 dominios informativos (Education, Health, Politics, Sport y Technology), lo que da un total de 15 checkpoints independientes.

El problema que resuelve es la clasificacion binaria de titulares: `0` para no clickbait y `1` para clickbait, con una longitud maxima de 128 tokens. Es relevante porque aborda un caso practico de moderacion y calidad informativa en indonesio, un idioma con menos recursos que el ingles, y porque publica tanto resultados in-domain como analisis cross-domain y de robustez ante sustitucion de sinonimos contextuales.

La arquitectura es un encoder IndoBERT con dropout (0.1) y una capa lineal sobre el token `[CLS]`. Los pesos se distribuyen como `state_dict` de PyTorch (`.pt`), no en formato `from_pretrained()`, lo que exige cargar el modelo mediante una clase personalizada. El repositorio ocupa 37.6 GB y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IndoBERT encoder + dropout (0.1) + capa lineal sobre `[CLS]` |
| Parametros totales | No disponible (depende del tamano: lite, base, large) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`.pt`) |

## Arquitectura y entrenamiento

Cada checkpoint es un encoder IndoBERT seguido de dropout con tasa 0.1 y una capa lineal de dos clases aplicada sobre la representacion del token `[CLS]`. Se ofrecen tres variantes de tamano: lite (basada en `indobenchmark/indobert-lite-base-p1`, ~129 MB por fichero), base (`indobenchmark/indobert-base-p1`, ~1.4 GB) y large (`indobenchmark/indobert-large-p1`, ~3.7 GB). La organizacion de ficheros es `<size>/<Domain>/best_model.pt`.

El entrenamiento usa AdamW con scheduler lineal y early stopping, learning rate 2e-5, batch size 32, hasta 4 epocas y semilla 42. Los datos son 5.000 titulares (1.000 por dominio) extraidos de medios indonesios (CNN Indonesia, Kompas, Detik, Tempo, Tribun News) publicados entre 2022 y 2026, etiquetados manualmente como clickbait o no clickbait. Cada dominio se dividio 70/15/15 (train/validation/test) de forma estratificada. Cada modelo de dominio se entrena solo con los titulares de ese dominio, lo que supone aproximadamente 700 titulares de entrenamiento por dominio. El dataset no se redistribuye en el repositorio.

## Capacidades

- Clasificacion binaria de titulares de noticias en indonesio: `0` = no clickbait, `1` = clickbait.
- Especializacion por dominio: 5 modelos independientes para Education, Health, Politics, Sport y Technology.
- Tres niveles de capacidad y coste computacional: lite, base y large.
- Evaluacion de robustez ante sustitucion de sinonimos contextuales al 10%, 20% y 30% de intensidad.
- Analisis cross-domain mediante matriz 5x5 de rendimiento entre dominios.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Moderacion de titulares en portales de noticias indonesios: el modelo clasifica titulares nuevos en tiempo real con una ventana de 128 tokens, suficiente para la longitud tipica de un titular, y puede integrarse en un pipeline de publicacion para marcar contenido sensacionalista antes de su difusion.
- Filtrado de feeds y agregadores: un agregador de noticias en indonesio puede usar el modelo base o large para puntuar titulares y priorizar o degradar contenido segun la probabilidad de clickbait, mejorando la calidad de la portada.
- Investigacion sobre robustez y cambio de dominio: el conjunto de 15 checkpoints y la matriz cross-domain permiten estudiar como se degrada un clasificador cuando se aplica a un dominio distinto del de entrenamiento, un caso frecuente en sistemas de moderacion reales.
- Auditoria de medios y estudios de calidad informativa: investigadores pueden medir la prevalencia de clickbait por dominio (salud, politica, deportes, etc.) en corpus historicos de 2022 a 2026 y comparar la evolucion entre medios.
- Deteccion de sensacionalismo en salud y politica: los modelos especializados de Health y Politics permiten un filtrado mas preciso en las categorias donde el clickbait tiene mayor impacto social, con Macro-F1 in-domain de 0.906 y 0.916 respectivamente en la variante base.
- Prototipado en entornos con recursos limitados: la variante lite (~129 MB) cabe en CPU o en GPU consumer y permite desplegar un clasificador de clickbait en servicios con presupuesto reducido, a costa de una ligera perdida de F1 frente a base y large.
- Generacion de datos etiquetados para entrenamiento: las predicciones de los modelos pueden usarse como preetiquetado debil para ampliar corpus de titulares indonesios antes de una revision humana.

## Benchmarks y rendimiento

Resultados in-domain en el conjunto de test de cada dominio (Macro-F1):

| Dominio | lite | base | large |
|---|---|---|---|
| Education | 0.923 | 0.931 | 0.933 |
| Health | 0.877 | 0.906 | 0.878 |
| Politics | 0.898 | 0.916 | 0.943 |
| Sport | 0.874 | 0.921 | 0.882 |
| Technology | 0.919 | 0.907 | 0.919 |

Los resultados cross-domain (matriz 5x5) y los de robustez ante perturbaciones estan en el repositorio de GitHub y en el dashboard de Streamlit, pero no se incluyen cifras concretas en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, la variante lite (~129 MB) es apta para CPU o GPU consumer, la base (~1.4 GB) requiere aproximadamente 2-3 GB de VRAM en fp32 y la large (~3.7 GB) aproximadamente 4-6 GB en fp32.
- GPU recomendadas: no disponible. Por tamano, las variantes lite y base caben en RTX 3060, RTX 4090 y similares; la large cabe en RTX 4090 y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, las tres variantes en GPUs con al menos 6 GB de VRAM (large) o 3 GB (base).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El autor proporciona un motor de inferencia en un Space de Hugging Face (`Gredss/indobert-clickbait-inference`) y un dashboard en Streamlit. Los pesos son `state_dict` de PyTorch y requieren una clase personalizada para cargarse.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, los tres tamanos se basan en los checkpoints publicos de IndoBERT (`indobert-lite-base-p1`, `indobert-base-p1`, `indobert-large-p1`) de IndoBenchmark, pero no se dispone de cifras comparativas de rendimiento frente a otros clasificadores de clickbait en indonesio.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| IndoBERT clickbait lite | No disponible | 128 tokens | MIT | Hugging Face |
| IndoBERT clickbait base | No disponible | 128 tokens | MIT | Hugging Face |
| IndoBERT clickbait large | No disponible | 128 tokens | MIT | Hugging Face |

## Limitaciones y advertencias

- Entrenado con aproximadamente 700 titulares por dominio, un regimen de pocos datos que limita la generalizacion.
- Solo se usan titulares, no el cuerpo de la noticia, por lo que el modelo no dispone de contexto adicional para decidir.
- El rendimiento cae en dominios distintos del de entrenamiento y ante texto perturbado; los detalles estan en la tesis y el repositorio.
- Las etiquetas provienen de un grupo reducido de anotadores y reflejan su criterio subjetivo.
- Los pesos son `state_dict` de PyTorch y no se cargan con `from_pretrained()`; requieren una clase personalizada, lo que anade friccion de integracion.
- El autor indica explicitamente que es codigo de investigacion, no una herramienta de moderacion lista para produccion.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un clasificador, el riesgo principal es la clasificacion erronea en dominios o estilos no vistos.
- La licencia MIT permite uso comercial, pero la falta de validacion en produccion y el tamano reducido de los datos aconsejan evaluacion previa en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/Gredss/indobert-clickbait-models
- Repositorio GitHub: https://github.com/gredss/responsible-ai-toolkit
- Dashboard Streamlit: https://clickbait-id.streamlit.app
- Space de inferencia: https://huggingface.co/spaces/Gredss/indobert-clickbait-inference
- Modelo base IndoBERT base: https://huggingface.co/indobenchmark/indobert-base-p1
- Modelo base IndoBERT large: https://huggingface.co/indobenchmark/indobert-large-p1
- Modelo base IndoBERT lite: https://huggingface.co/indobenchmark/indobert-lite-base-p1
