# iBinh/Hy-MT2-1.8B-GGUF

## Resumen

Hy-MT2-1.8B-GGUF es una version cuantizada en formato GGUF del modelo de traduccion automatica Hy-MT2-1.8B, desarrollado originalmente por Tencent y republicado por el usuario iBinh bajo licencia Apache-2.0. El modelo cubre 36 idiomas, entre ellos el espanol, el ingles, el chino, el aleman, el frances, el arabe y lenguas de bajos recursos como el tibetano, el mongol o el uigur, lo que lo sitúa como una alternativa ligera para traduccion multilingue.

El artefacto publicado es una cuantizacion realizada con el metodo imatrix, pensada para ejecutarse en entornos con memoria limitada y con herramientas compatibles con GGUF como llama.cpp u Ollama. El peso total del repositorio es de 1,1 GB, coherente con un modelo de 1.791.080.448 parametros (~1,8 mil millones). La model card indica que se trata de una copia destinada a un bot interno ("FEIT Bot") y que el publicador no ha entrenado ni cuantizado el modelo por su cuenta.

Es relevante porque ofrece capacidades de traduccion multilingue en un tamano que cabe en GPUs de consumo y en CPU, con una licencia permisiva (Apache-2.0), aunque la informacion tecnica publicada en este repositorio es muy escasa y el modelo base no documenta aqui detalles de entrenamiento, benchmarks ni arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no detalla la arquitectura interna del modelo base) |
| Parametros totales | 1.791.080.448 (~1,8B) |
| Parametros activos | No aplica (no se documenta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (no se especifican los niveles concretos Q4, Q5, Q8, etc.) |
| Idiomas soportados | 36: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base tencent/Hy-MT2-1.8B en el repositorio consultado: no se indica si es un transformer denso, un modelo con atencion lineal, un hibrido o una variante MoE, ni se detalla la longitud de contexto nativa. El unico dato estructural disponible es el numero exacto de parametros (1.791.080.448) y que el formato redistribuido es GGUF.

Respecto al entrenamiento, la model card del repositorio no aporta informacion sobre volumen de tokens, composicion del corpus, tecnicas de alineacion (RLHF, DPO u otras) ni datos de preentrenamiento. El autor indica explicitamente que no ha entrenado ni cuantizado el modelo: los archivos provienen de repositorios publicos de Hugging Face. La cuantizacion se ha realizado con el metodo imatrix, que introduce informacion de importancia de activaciones para reducir la perdida de calidad en modelos comprimidos, aunque no se especifica el esquema de cuantizacion exacto aplicado.

## Capacidades

- Traduccion automatica entre los 36 idiomas listados, tanto desde y hacia el ingles como entre pares de idiomas no ingleses.
- Cobertura de idiomas de bajos recursos como tibetano (bo), kazajo (kk), mongol (mn), uigur (ug), jemer (km), birmano (my), gujarati (gu), urdu (ur), telugu (te), marati (mr), tamil (ta) y bengali (bn).
- Pipeline de Hugging Face declarado como `translation`, con tag `conversational`, lo que indica uso en entradas conversacionales o de chat.
- Compatible con endpoints (tag `endpoints_compatible`) para despliegue gestionado.
- No se documentan capacidades de generacion de codigo, matematicas, vision, tool calling, agentes, modo de razonamiento ni audio en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo permite traducir manuales, guias y fichas de producto de forma local en un portatil con unos pocos GB de RAM, sin necesidad de enviar contenido a servicios en la nube, gracias a su tamano de 1,8 mil millones de parametros y formato GGUF.
- Localizacion de interfaces de aplicacion: integrado en un pipeline de CI que procese archivos de cadenas (JSON, PO, YAML) y traduzca los textos a los idiomas del catalogo (36 idiomas), reduciendo el coste frente a APIs comerciales de traduccion.
- Atencion al cliente en idiomas minoritarios: soporte de conversaciones traducidas al vuelo para lenguas como tibetano, mongol o uigur, donde los proveedores comerciales suelen tener cobertura limitada o inexistente.
- Traduccion en entornos sin conectividad: el despliegue con llama.cpp u Ollama permite operar en dispositivos aislados o con privacidad estricta, como equipos de campo o entornos sanitarios, manteniendo los datos dentro de la organizacion.
- Preprocesado de corpus para investigacion en PLN: traduccion masiva de conjuntos de datos entre idiomas para estudios comparativos o construccion de corpus paralelos, con la ventaja de que la licencia Apache-2.0 permite redistribucion del modelo y de los artefactos generados.
- Moderacion de contenido multilingue: traduccion previa de mensajes usuarios a un idioma comun para ejecutar clasificadores de toxicidad o abuso en un pipeline de moderacion.
- Prototipado de asistentes conversacionales bilingues: el tag `conversational` sugiere uso en dialogos con traduccion integrada, util para bots de mensajeria en mercados con varios idiomas oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,1 GB, lo que sugiere cuantizaciones en torno a 4-6 bits. En FP16 serian necesarios aproximadamente 3,6 GB de VRAM; en cuantizacion Q4 el consumo se situaria en torno a 1-1,3 GB, y en Q8 alrededor de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar la version FP16 (por ejemplo RTX 3050, RTX 4060, T4); las cuantizaciones GGUF cabe en GPUs de 2-4 GB (GTX 1650, RTX 2050). Para despliegues de alto rendimiento, A100, H100 o L40S estan sobradamente dimensionadas y permiten procesar lotes grandes, aunque no se documentan latencias concretas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas, incluido hardware integrado con memoria compartida si se usa llama.cpp en CPU.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte GGUF) y servidores compatibles con endpoints de Hugging Face. El tag `transformers` en los metadatos es generico y conviene verificar que los repositorios GGUF concretos se cargan correctamente con cargadores nativos.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Traduccion multilingue |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-GGUF (este) | 1,8B | No disponible | Apache-2.0 | GGUF | Si, 36 idiomas |
| tencent/Hy-MT2-1.8B | 1,8B | No disponible | Apache-2.0 (segun modelo base) | Safetensors (original) | Si, 36 idiomas |
| NLLB-200-distilled-600M | 0,6B | 512 tokens (estandar) | CC-BY-NC 4.0 | Safetensors / PyTorch | 200 idiomas, pero licencia no comercial |
| M2M-100 418M | 0,4B | 512 tokens | MIT | PyTorch | Si, 100 idiomas |

El modelo comparte base con tencent/Hy-MT2-1.8B y se diferencia de el por el formato GGUF y la cuantizacion. Frente a NLLB-200, la principal ventaja es la licencia Apache-2.0 que permite uso comercial, y frente a M2M-100 el mayor numero de parametros puede ofrecer mejor calidad a costa de mas recursos.

## Limitaciones y advertencias

- La informacion publicada en el repositorio es minima: no se documentan la arquitectura, el contexto, la composicion del entrenamiento ni la calidad de las traducciones con benchmarks, lo que dificulta evaluar su idoneidad antes de desplegarlo.
- Al ser una cuantizacion GGUF con imatrix de un modelo base, puede haber perdida de calidad respecto al original en idiomas de bajos recursos o en textos largos, aunque no se publican mediciones.
- La model card esta redactada en vietnamita y menciona que el repositorio es una copia para un bot interno concreto; el autor no ha verificado el proceso de cuantizacion ni publica los scripts usados.
- No se especifican los niveles de cuantizacion disponibles ni las condiciones bajo las que se aplico imatrix, lo que dificulta reproducir el proceso.
- Riesgo de alucinacion en traducciones de textos ambiguos o tecnicos: no hay informacion sobre evaluacion de fidelidad.
- Riesgo de sesgo linguistico hacia el chino e ingles por ser los idiomas principales del desarrollador original (Tencent), no documentado en el repositorio.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar que el modelo base original mantiene la misma licencia y que no existen restricciones adicionales en la cadena de derivacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iBinh/Hy-MT2-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
