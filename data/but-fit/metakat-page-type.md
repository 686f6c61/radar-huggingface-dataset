# BUT-FIT/metakat-page-type

## Resumen

MetaKat page-type es un paquete de clasificacion de paginas para documentos digitalizados desarrollado por BUT-FIT (Universidad Tecnica de Brno, Facultad de Tecnologias de la Informacion). El modelo resuelve el problema de identificar el tipo de pagina (portada, indice, cuerpo, bibliografia, etc.) y detectar el inicio de documento dentro de secuencias de paginas escaneadas, combinando informacion visual, texto OCR y estadisticas de maquetacion. No se trata de un modelo generativo, sino de un clasificador de secuencias empaquetado como bundle de checkpoints para el motor MetaKat page-type.

El bundle agrupa tres artefactos: un clasificador de secuencias de paginas (`context.pt`) construido sobre un backbone Google MiniBERT modificado y afinado, un codificador de imagenes DINOv2 ViT-B/14 con registros afinado (`dino/exported_last.pt`) y un codificador de texto mmBERT-base de JHU CLSP (`mmbert/`). La relevancia actual radica en su enfoque multimodal y sensible al contexto: en lugar de clasificar cada pagina de forma aislada, utiliza las paginas vecinas como contexto, lo que mejora la robustez en documentos con maquetacion heterogenea.

El repositorio ocupa 1,6 GB y se distribuye bajo una licencia compuesta (Apache 2.0 para los artefactos derivados de MiniBERT y DINOv2, MIT para mmBERT). No se han publicado datos de descargas ni likes, y la model card no detalla el rendimiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bundle multimodal: clasificador de secuencias sobre MiniBERT (texto) + DINOv2 ViT-B/14 con registros (imagen) + mmBERT-base (texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (usa paginas vecinas como contexto, sin cifra publicada) |
| Tipos de cuantizacion | no disponible (checkpoints en formato PyTorch `.pt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 y MIT (compuesta, ver detalle por artefacto) |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El sistema es un clasificador de secuencias de paginas, no un modelo de lenguaje generativo. El artefacto principal, `context.pt`, incorpora un backbone Google MiniBERT (bert_uncased_L-4_H-256_A-4) modificado y afinado, y procesa la secuencia de paginas incorporando contexto de paginas vecinas. Esto permite predecir el tipo de cada pagina y detectar el inicio de documento, algo que un clasificador pagina a pagina no puede hacer.

El bundle combina tres senales: un codificador visual DINOv2 ViT-B/14 con registros afinado sobre imagenes de pagina, un codificador de texto mmBERT-base de JHU CLSP sobre el texto OCR y estadisticas de maquetacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (poco probables en un clasificador de este tipo). Tampoco se especifican innovaciones de decodificacion.

## Capacidades

- Clasificacion del tipo de pagina en documentos digitalizados a partir de imagen de pagina, texto OCR y estadisticas de maquetacion.
- Deteccion del inicio de documento dentro de una secuencia de paginas.
- Clasificacion sensible al contexto: utiliza paginas vecinas para mejorar la prediccion de cada pagina.
- Procesamiento multimodal: combina senales visuales (DINOv2) y textuales (MiniBERT, mmBERT).
- Integracion con el motor MetaKat page-type mediante el bundle de checkpoints empaquetado.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes ni audio.

## Casos de uso

- Digitalizacion de fondos bibliograficos: clasificar automaticamente cada pagina escaneada (portada, indice, cuerpo, anexos) para estructurar el documento antes de la indexacion, aprovechando la combinacion de imagen y OCR.
- Segmentacion de documentos en pipelines de OCR: detectar el inicio de documento y los limites entre documentos dentro de un lote escaneado, usando el contexto de paginas vecinas para evitar cortes erroneos.
- Enriquecimiento de metadatos en repositorios digitales: asignar tipos de pagina a nivel de pagina para mejorar la navegacion y la busqueda dentro de colecciones historicas.
- Preprocesado para sistemas de recuperacion (RAG) sobre corpus escaneados: descartar o etiquetar paginas irrelevantes (portadas, indices) antes de la extraccion de texto y la fragmentacion.
- Control de calidad en procesos de digitalizacion masiva: identificar paginas mal clasificadas o secuencias anomalas revisando las predicciones del clasificador sobre lotes completos.
- Archivado y cumplimiento documental: clasificar expedientes administrativos escaneados por tipo de pagina para aplicar politicas de retencion o extraccion selectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,6 GB, por lo que la inferencia cabe previsiblemente en GPUs de consumo, pero no se publican cifras de memoria.
- GPU recomendadas: no disponibles. Dado el tamano del bundle (ViT-B/14 y modelos BERT pequenos), es probable que funcione en GPUs consumer tipo RTX 3060 o superiores, aunque no esta confirmado.
- Cabe en GPU de consumo: probablemente si, sin datos oficiales.
- Opciones de despliegue: el bundle esta pensado para el motor MetaKat page-type; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de tipo de pagina con contexto multimodal.

## Limitaciones y advertencias

- No es un modelo generativo: no sirve para generacion de texto, razonamiento general ni tareas de codigo.
- No se documentan los idiomas soportados; el backbone MiniBERT es uncased en ingles, lo que puede limitar el rendimiento en otros idiomas.
- No se publican metricas de rendimiento, por lo que no es posible evaluar su calidad frente a alternativas.
- Licencia compuesta: Apache 2.0 para `context.pt` y `dino/exported_last.pt`, MIT para `mmbert/`; es necesario respetar las condiciones de cada artefacto y de los modelos upstream.
- Riesgo de errores en documentos con maquetacion atipica o secuencias de paginas incompletas, dado que el clasificador depende del contexto de paginas vecinas.
- El bundle esta empaquetado para el motor MetaKat page-type; su uso fuera de ese motor no esta documentado.
- No se dispone de informacion sobre sesgos, alucinacion (no aplica en sentido generativo) ni caveats de produccion adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/BUT-FIT/metakat-page-type
- Google MiniBERT (backbone): https://huggingface.co/google/bert_uncased_L-4_H-256_A-4/tree/387825ce42dbb39b87911cdf8e383ee3b25184f8
- DINOv2 con registros (model card): https://github.com/facebookresearch/dinov2/blob/main/MODEL_CARD.md#dinov2-with-registers
- JHU CLSP mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base/tree/c5955035435e2bf121cde7f3c8863ef52ff35d82
- Licencia Apache 2.0 (referencia en el repo): https://huggingface.co/BUT-FIT/metakat-page-type/blob/main/LICENSE-Apache-2.0
- Licencia MIT de mmBERT (referencia en el repo): https://huggingface.co/BUT-FIT/metakat-page-type/blob/main/mmbert/LICENSE
