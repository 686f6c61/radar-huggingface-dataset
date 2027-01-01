# Angshul/SpliNet

## Resumen

SpliNet es un modelo de lenguaje tipo Transformer encoder de 12 capas y 82,9 millones de parametros, desarrollado por Angshul Majumdar y publicado en Hugging Face bajo el identificador `Angshul/SpliNet`. Su propuesta principal es sustituir la mezcla de tokens mediante self-attention aprendida por un operador de mezcla fijo basado en una B-spline cardinal unilateral de orden 2, sin parametros entrenables en el mecanismo de mezcla. El resultado es una arquitectura attention-free inspirada en FNet, con complejidad lineal respecto a la longitud de secuencia.

El modelo se ha preentrenado desde cero sobre 2.000 millones de tokens del corpus C4 en ingles, con un objetivo de modelado de lenguaje enmascarado (MLM) y una longitud maxima de secuencia de 512 tokens. Esta orientado a tareas de relleno de huecos (`fill-mask`) y a servir como base experimental para investigar alternativas a la atencion cuadratica en modelos de lenguaje.

Su relevancia actual es fundamentalmente de investigacion: demuestra que un operador de mezcla fijo derivado de B-splines puede entrenarse de forma estable a escala de decenas de millones de parametros, lo que permite estudiar el equilibrio entre coste computacional, parametros dedicados al mixer y calidad del modelo en tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con mezcla de tokens mediante B-spline cardinal unilateral de orden 2 (attention-free) |
| Parametros totales | 82.894.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se han publicado versiones cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`custom_code` activado, requiere `trust_remote_code=True`) |

Otros hiperparametros relevantes: 12 capas, dimension oculta de 768, 12 cabezas, anchura de FFN de 3.072, vocabulario de 32.000 tokens, radio de spline de 16 y 0 parametros entrenables en el mixer. Tamanio del repositorio en el Hub: 0,3 GB.

## Arquitectura y entrenamiento

SpliNet mantiene el esqueleto habitual de un Transformer encoder (normalizacion, subcapa de mezcla de tokens y FFN con anchura 4x respecto a la dimension oculta), pero elimina la self-attention. En su lugar, cada capa aplica un operador de mezcla fijo definido por una B-spline cardinal unilateral de orden 2 con radio 16. Al no tener parametros entrenables, la mezcla no aprende patrones de atencion sino que fija una funcion de suavizado local sobre la secuencia; los parametros entrenables se concentran en las proyecciones y en las FFN, lo que da el total de 82.894.592 parametros entrenables.

El preentrenamiento se realizo desde cero con 2.000 millones de tokens de C4 y 5,12 millones de tokens de validacion, usando un objetivo MLM con 77 de cada 512 posiciones enmascaradas. El optimizador fue AdamW en precision BF16 sobre una NVIDIA A100-SXM4-80GB. Al final del entrenamiento se reporta una perdida MLM de 4,614502 y una perplejidad MLM de 100,937575. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Relleno de huecos (masked language modeling) en ingles, con hasta 512 tokens de contexto.
- Generacion de representaciones contextuales de tokens para tareas encoder (clasificacion, extraccion de caracteristicas, similitud semantica).
- Mezcla de informacion global de secuencia con coste lineal respecto a la longitud de entrada, gracias a la B-spline de orden 2 y radio 16.
- Modelado de lenguaje enmascarado sobre vocabulario propio de 32.000 tokens con tokenizador dedicado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explicito ni modo de pensamiento.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion experimental sobre arquitecturas attention-free: SpliNet permite comparar un mixer fijo basado en B-splines con FNet, Nystromformer o Linformer bajo el mismo presupuesto de entrenamiento de 2.000 millones de tokens, usando la perdida MLM y la perplejidad (100,94) como referencia.
- Pruebas de coste y escalado en contexto corto: al tener coste lineal en la mezcla de tokens, sirve para medir el impacto real del coverage del operador (radio 16) en tareas de hasta 512 tokens frente a atencion cuadratica.
- Clasificacion de texto y analisis de sentimiento en ingles: las representaciones del encoder pueden usarse como backbone con una cabeza ligera de clasificacion en conjuntos de reseñas, tickets o noticias, aprovechando el preentrenamiento MLM sobre C4.
- Rellenado de plantillas y autocompletado asistido en formularios: el pipeline `fill-mask` permite sugerir tokens en huecos de plantillas fijas de hasta 512 tokens, util para prototipos de interfaces de etiquetado.
- Base para destilacion y ablaciones academicas: como modelo pequeno (82,9 M de parametros) y con pesos en safetensors, permite ejecutar ablaciones sobre radio de spline, orden y numero de capas en un solo A100.
- Extraccion de caracteristicas para sistemas de busqueda semantica sencilla: embeddings de tokens y de frases en ingles para indexar documentos cortos (abstracts, titulares, descripciones), con la salvedad de la longitud de 512 tokens.
- Educacion y demostracion de conceptos: resultado de referencia para explicar en clases o articulos la sustitucion de self-attention por funciones fijas analiticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de calidad reportados por el autor son la perdida MLM (4,614502) y la perplejidad MLM (100,937575) sobre 5.120.000 tokens de validacion de C4.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 0,33 GB para los pesos (82,9 M de parametros) mas memoria para activaciones y cache de claves, que en este caso no existe al no haber self-attention; en la practica deberia caber holgadamente por debajo de 1-2 GB con lotes pequenos y secuencia de 512.
- GPU recomendadas: cualquiera con BF16 o FP16 y al menos 2 GB de VRAM; el entrenamiento original se hizo en NVIDIA A100-SXM4-80GB, pero no se requiere para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares, incluso en modo CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (el modelo usa codigo personalizado). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; para entornos de produccion habria que convertir los pesos o exportarlos a un formato soportado.
- Latencia y throughput estimados: no disponibles. Con 82,9 M de parametros y mezcla de complejidad lineal el coste theoretical es bajo, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo de mezcla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpliNet (`Angshul/SpliNet`) | 82,9 M | 512 | B-spline cardinal de orden 2, radio 16, 0 parametros entrenables | AGPL-3.0 | Hugging Face, requiere `trust_remote_code` |
| BERT-base uncased | 110 M | 512 | Self-attention aprendida | Apache-2.0 | Hugging Face, amplio ecosistema |
| FNet-base | ~92 M | 512 | Transformada de Fourier fija (unitary Fourier) | Apache-2.0 | Hugging Face, ecosistema transformers |
| RoBERTa-base | 125 M | 512 | Self-attention aprendida | MIT | Hugging Face, amplio ecosistema |

La comparativa se limita a modelos tambien de tipo encoder y contexto corto. No se dispone de cifras de rendimiento en benchmarks para situar a SpliNet respecto a BERT-base, FNet-base o RoBERTa-base; solo la perplejidad MLM reportada por el autor.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre C4 en ingles, hereda los sesgos del corpus web; no se documenta ningun analisis de sesgo.
- Alucinacion: es un modelo MLM y un backbone encoder; no se ha disenado para generacion libre de texto largo y sus usos generativos deberian tratarse con cautela.
- Contexto: la ventana es de 512 tokens, lo que excluye documentos largos o conversaciones multi-turno extensas.
- Idioma: solo ingles. No se reporta rendimiento en castellano ni en otros idiomas.
- Licencia: AGPL-3.0. Uso comercial permitido dentro de los terminos de la licencia, pero implica obligaciones de copyleft fuerte (distribucion del codigo fuente de la obra derivada) que pueden no encajar en productos propietarios.
- Codigo personalizado: el modelo requiere `trust_remote_code=True`, lo que obliga a revisar el codigo del repositorio antes de ejecutarlo en produccion.
- Calidad: la perplejidad MLM de 100,94 sobre C4 es alta para un modelo de 82,9 M de parametros, lo que indica que es un modelo de investigacion y no un backbone listo para produccion.
- Despliegue: no se han publicado pesos cuantizados ni conversion a GGUF; hay que hacer el trabajo adicional para llevar el modelo a entornos de inferencia optimizada.
- Fecha de creacion: el Hub indica 2026-10-02, con actualizacion del 2027-01-01; el mantenimiento posterior no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Angshul/SpliNet
- Paper en OpenReview: https://openreview.net/forum?id=nWHnuiEF3C
- Repositorio GitHub: https://github.com/AngshulMajumdar/SpliNet
- Dataset de preentrenamiento: https://huggingface.co/datasets/allenai/c4
