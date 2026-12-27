# lovetech-ai/multimodal-classifier-large

## Resumen

`lovetech-ai/multimodal-classifier-large` es un codificador multimodal de 417 millones de parametros desarrollado por LoveTech AI que unifica texto libre, variables numericas y variables categoricas en un unico pase de extremo a extremo. Resuelve un problema clasico de Machine Learning tabular: combinar senales de texto (que suelen requerir un modelo de lenguaje aparte) con columnas numericas y categoricas (que normalmente se delegan a GBDT como LightGBM) sin recurrir a pipelines hibridos de dos etapas.

El modelo pertenece a la familia `A6_tri_k64` de LoveTech AI y actua como el tier de maxima precision de la misma, con 417,08 M de parametros activos y pesos en safetensors (1,7 GB de repositorio, 834 MB en bf16). Soporta cinco tipos de tarea simultaneamente: clasificacion binaria, multiclase, ordinal, multietiqueta y regresion continua (mediante 64 bins HL-Gauss).

Su relevancia inmediata reside en dos factores. Primero, esta publicado bajo licencia Apache-2.0 y el autor declara cero datasets de entrenamiento no comerciales, lo que simplifica su adopcion en produccion. Segundo, su soporte nativo de contexto largo (hasta 7.991 tokens de texto con atencion global completa) y hasta K menor o igual a 64 columnas originales lo posiciona para tareas donde el texto y las cifras interactuan de forma compleja, como la evaluacion de solicitudes o la deteccion de fraude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `A6_tri_k64`: `TriViewNumEncoder` (PLE-32 + codificacion sin/cos/sign-log10 + valor legible con 3 cifras significativas) con empalme en capas 14/28, Tabular Skip y modulacion FiLM |
| Parametros totales | 417.075.036 (417,08 M) |
| Parametros activos | 417,08 M (el autor indica 0 de sobrecarga por cabezas de entrenamiento; no es un modelo MoE) |
| Longitud de contexto | Hasta 7.991 tokens de texto con atencion global completa; hasta K menor o igual a 64 columnas nativas, con compresion Perceiver para K mayor que 64 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos se publican en fp32 y bf16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0, con atribucion obligatoria mediante fichero `NOTICE` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador basado en Transformer con una rama numerica dedicada denominada `TriViewNumEncoder`, que representa cada variable numerica de tres formas complementarias: codificacion PLE-32 (Piecewise Linear Encoding con 32 bins), transformaciones sin/cos/sign-log10 y el valor literal legible con tres cifras significativas. Esas tres vistas se fusionan con la representacion textual en un empalme situado en las capas 14 y 28 de la red, complementado con conexiones residuales tabulares (Tabular Skip) y mecanismos de modulacion FiLM para condicionar la representacion textual a partir de la numerica. El autor denomina a esta configuracion `A6_tri_k64` y la comparte con el resto de modelos de la familia.

El entrenamiento se realizo sobre 549 mundos reales y sinteticos contrafactuales de permisos comerciales, con un total de 3,08 millones de filas. Posteriormente se aplico un ajuste de enfriamiento de 800 pasos denominado Regression & Cross-Modal Cooldown, orientado a regresion y coherencia entre modalidades, que segun el autor mejoro todos los tipos de tarea. La model card no detalla el numero total de tokens procesados, la composicion exacta del dataset ni si se empleo RLHF, DPO u otra fase de alineacion; esos datos figuran como no disponibles. Si se menciona el uso de cuantizacion por 64 bins HL-Gauss para la cabeza de regresion continua.

## Capacidades

- Clasificacion tabular multimodal en modo binario, multiclase, ordinal y multietiqueta, combinando texto libre, columnas numericas y columnas categoricas en una sola pasada.
- Regresion continua sobre el mismo pipeline multimodal mediante discretizacion HL-Gauss en 64 bins.
- Modo puro de texto (`K = 0`), que permite usar el modelo como clasificador textual sin columnas tabulares.
- Contexto largo con atencion global completa hasta 7.991 tokens, utiles para campos de texto extensos (descripciones, informes, historiales).
- Manejo nativo de tablas anchas: hasta 64 columnas sin compresion y compresion Perceiver por encima de ese umbral.
- API de preprocesado propia, `MultimodalTablePreprocessor`, compartida por toda la familia de modelos.
- Carga mediante `transformers` con codigo personalizado (`custom_code` en los tags del repositorio).
- No dispone de vision, audio, generacion de texto abierta, tool calling ni modo de razonamiento explicito: es un codificador de discriminacion, no un generador.

## Casos de uso

- Evaluacion de riesgo crediticio: campos descriptivos libres (historial, notas del analista) junto a variables numericas de deuda e ingresos y categoricas de sector; el modelo procesa todo en un unico pase y puede emitir tanto la decision binaria como una puntuacion continua de riesgo.
- Deteccion de fraude en transacciones: combinacion de texto de comercio, importe, frecuencia y categoria de producto; la ventana de 7.991 tokens permite incluir descripciones largas o concatenar historial textual del cliente sin truncar.
- Enrutamiento y triaje de tickets de soporte: texto del ticket mas metadatos estructurados (prioridad numerica, producto categorico, antiguedad); con 293 documentos por segundo en GPU a L=512 y K=16 es viable atender volumenes altos en tiempo casi real.
- Scoring de leads y priorizacion comercial: variables de formulario mas notas de llamadas; el modelo soporta clasificacion ordinal para niveles de prioridad y regresion para estimar valor esperado.
- Etiquetado multietiqueta de catalogos: asignacion simultanea de varias categorias a un item descrito por texto y atributos numericos como precio, stock o antiguedad; el soporte de multilabel y de K hasta 64 columnas encaja con taxonomias de producto.
- Analisis de encuestas abiertas con datos demograficos: respuestas de texto libre junto a edad, region categorica y puntuaciones Likert; permite predecir abandono o satisfaccion sin construir dos modelos separados.
- Control de calidad en banca o seguros: expedientes con texto descriptivo y cifras de siniestro; la regresion continua sobre 64 bins permite estimar importes esperados, y el modo `K = 0` cubre los documentos sin campos estructurados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (columna `verified: false` en el model-index, es decir, no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| Holdout multimodal sellado de 29 tablas no tocadas (13 dominios) | Media, 29 tablas (N=1.000, 3 semillas) | 49,02 |
| Holdout multimodal sellado de 29 tablas no tocadas (13 dominios) | F1 de clasificacion (N=1.000) | 50,51 |
| Holdout multimodal sellado de 29 tablas no tocadas (13 dominios) | R² de regresion (N=1.000) | 45,69 |
| Holdout multimodal sellado de 29 tablas no tocadas (13 dominios) | Media, 29 tablas (N=500, 3 semillas) | 45,02 |
| Suite completa de 31 tablas | Media, 31 tablas (N=1.000, 3 semillas) | 47,49 |
| Diagnostico contrafactual de 36 mundos de industrias no vistas | F1 de clasificacion en test | 88,34 |
| Diagnostico contrafactual de 36 mundos de industrias no vistas | Habilidad de interaccion 2x2 en clasificacion | 58,79 |
| Diagnostico contrafactual de 36 mundos de industrias no vistas | R² de regresion en test | 87,07 |
| Diagnostico contrafactual de 36 mundos de industrias no vistas | Habilidad de interaccion 2x2 en regresion | 85,92 |

Tasas de victoria declaradas por el autor sobre las 29 tablas no vistas con N=1.000: supera a LightGBM en 25 de 29 (9 de 9 en regresion), a LightGBM+TF-IDF en 24 de 29, a un hibrido GBDT de 4 pliegues OOF en 22 de 29 y a un modelo solo de texto de 150 M en 20 de 29. El autor cifra la ventaja frente al hibrido GBDT en +7,4 puntos (y +9,1 puntos con N=500).

Rendimiento medido por el autor con K=16:

| Entorno | L=128 | L=512 | L=2048 |
|---|---|---|---|
| RTX 5090, bf16 (docs/s) | 1.152 | 293 | 58,5 |
| CPU (docs/s) | 2,3 (441,9 ms por documento) | No disponible | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de modelos de lenguaje, ya que el modelo no es un generador de texto.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,7 GB en fp32 y 0,85 GB en bf16 para los pesos, mas el coste de activaciones, que crece con la longitud de la secuencia de texto; no se dispone de cifras oficiales de VRAM pico para L=2048.
- GPU recomendadas: el autor reporta mediciones en RTX 5090 en bf16; por tamano, cabe con holgura en RTX 4090, L40S, A100 y H100, con consumo de memoria reducido frente a modelos de 7B o mayores.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 4 GB o mas de VRAM efectiva en bf16 o fp32, incluidas RTX 3060, RTX 4070 y superiores.
- Despliegue en CPU: soportado segun el autor, con 441,9 ms por documento a L=128 y K=16 (2,3 documentos por segundo).
- Opciones de despliegue: `transformers` con `trust_remote_code` activado (el repositorio usa `custom_code`); el autor no documenta integracion directa con vLLM, llama.cpp, Ollama ni TGI, por lo que estas vias figuraban como no disponibles.
- Latencia y throughput: 1.152 docs/s en RTX 5090 a L=128 y K=16, 293 docs/s a L=512 y 58,5 docs/s a L=2048; el throughput cae de forma aproximadamente cuadratica en L, coherente con atencion global completa.

## Comparativa con modelos similares

El autor publica la propia familia como alternativa natural; dentro de la misma arquitectura `A6_tri_k64`:

| Modelo | Parametros | Media 29 tablas (1k / 500) | F1 clasificacion (1k) | R² regresion (1k) | GPU L=512, K=16 | CPU L=128, K=16 |
|---|---|---|---|---|---|---|
| multimodal-classifier-large (este) | 417,1 M | 49,02 / 45,02 | 50,51 | 45,69 | 293 docs/s | 441,9 ms |
| multimodal-classifier-base | 162,3 M | 47,54 / 44,13 | 49,53 | 43,13 | 685 docs/s | 202,3 ms |
| multimodal-classifier-small | 74,8 M | 47,28 / 43,27 | 49,10 | 43,24 | 1.335 docs/s | 83,6 ms |
| multimodal-classifier-tiny | 35,7 M | 45,50 / 42,94 | 47,12 | 41,92 | 2.493 docs/s | 32,9 ms |

Frente a alternativas externas, el autor solo reporta comparaciones agregadas con LightGBM (25 de 29 victorias), LightGBM+TF-IDF (24 de 29) y un hibrido GBDT de 4 pliegues OOF (22 de 29), sin cifras detalladas por modelo en la informacion disponible. No hay comparativa publicada frente a codificadores tabulares-textuales de terceros como TabPFN o modelos de la familia TAPAS/FT-Transformer, por lo que esa comparacion figura como no disponible.

## Limitaciones y advertencias

- Todos los resultados de benchmarks estan marcados como `verified: false`: proceden de suites y metricas propias del autor, no de conjuntos publicos estandar, y no han sido reproducidos de forma independiente.
- El modelo solo soporta ingles; cualquier entrada en otro idioma degradara la representacion textual.
- Es un codificador de clasificacion y regresion, no un generador: no sirve para chat, resumen generativo, codigo ni razonamiento libre.
- La ventana de contexto es de 7.991 tokens: textos mas largos requieren truncado o segmentacion previa, y el coste de inferencia crece de forma marcada con L (de 1.152 a 58,5 docs/s entre L=128 y L=2048 en el autor).
- El manejo de tablas con mas de 64 columnas recurre a compresion Perceiver, con posible perdida de senal en columnas de baja densidad; el autor no publica cifras de degradacion.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de calibracion: en las 29 tablas no vistas, la media de 49,02 y el R² de 45,69 indican que el rendimiento en dominios fuera de distribucion es sensiblemente inferior al de las 36 pruebas sinteticas (F1 88,34, R² 87,07), lo que sugiere sobreajuste a las condiciones de prueba simuladas.
- Sesgos: no se documentan analisis de sesgo por demografia, genero o grupo socioeconomico, un riesgo relevante en usos de credito o seguros.
- Licencia Apache-2.0 con atribucion obligatoria mediante `NOTICE`: el uso comercial esta permitido, pero requiere conservar los avisos; la afirmacion de "cero datasets no comerciales" es una declaracion del autor sin auditoria publica.
- El repositorio incluye codigo personalizado (`custom_code`), por lo que la carga exige `trust_remote_code=True` y auditar el codigo remoto antes de ejecutarlo en entornos de produccion.
- Con 30 descargas y 0 me gusta, el modelo es muy reciente (creado el 23 de diciembre de 2026) y carece de validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lovetech-ai/multimodal-classifier-large
- `lovetech-ai/multimodal-classifier-base`: https://huggingface.co/lovetech-ai/multimodal-classifier-base
- `lovetech-ai/multimodal-classifier-small`: https://huggingface.co/lovetech-ai/multimodal-classifier-small
- `lovetech-ai/multimodal-classifier-tiny`: https://huggingface.co/lovetech-ai/multimodal-classifier-tiny
- `lovetech-ai/multimodal-regressor-base`: https://huggingface.co/lovetech-ai/multimodal-regressor-base
- Organizacion LoveTech AI en Hugging Face: https://huggingface.co/lovetech-ai
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
