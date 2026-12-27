# Mymovies72/Unlimited-OCR-2

## Resumen

Unlimited OCR Works 2 (Unlimited-OCR-2) es un modelo de vision-language desarrollado por Baidu, orientado a la extraccion de texto y el parseo estructural de documentos a partir de imagenes. Se trata de un modelo de 3.343.978.497 parametros (unos 3,34 mil millones) con pesos en safetensors, publicado bajo licencia MIT y con soporte multilingue. Su pipeline en Hugging Face es `image-text-to-text`.

La propuesta tecnica del modelo es la atencion de ventana deslizante con referencias dispersas (Sparse Reference Sliding Window Attention, SR-SWA), que comprime las interacciones texto-visual de secuencias ultralargas a un conjunto fijo de referencias de trabajo (por ejemplo, 512 tokens). Segun la model card, esto acota la complejidad computacional y mantiene la latencia por paso de decodificacion y la huella de memoria casi constantes con independencia de la longitud del documento, lo que permite un parseo de horizonte ilimitado dentro de una ventana de contexto finita.

El modelo es relevante porque traslada el parseo de documentos largos (decenas y hasta cientos de paginas) a una arquitectura que evita el escalado cuadratico de la atencion y los cuellos de botella de memoria. La model card afirma alcanzar estado del arte en benchmarks de documentos de decenas de paginas (MPDocBench) y de cientos de paginas (MarathonDocBench), aunque no se han proporcionado cifras concretas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con Sparse Reference Sliding Window Attention (SR-SWA); codigo personalizado (`custom_code`) |
| Parametros totales | 3.343.978.497 (aproximadamente 3,34 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en cifras absolutas; la model card indica parseo de horizonte ilimitado mediante ventana fija de referencias (ejemplo citado: 512 tokens) |
| Tipos de cuantizacion | no disponible (los pesos se ofrecen en safetensors; `torch_dtype=torch.bfloat16` en el ejemplo de inferencia) |
| Idiomas soportados | Multilingue (sin listado de idiomas concretos) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un vision-language de tipo transformer con un mecanismo propio denominado Sparse Reference Sliding Window Attention (SR-SWA). La idea central es que las interacciones de atencion entre texto y vision dejan de operar sobre la secuencia completa y se comprimen a un conjunto fijo de referencias de trabajo (la model card cita 512 tokens como ejemplo). De este modo, la complejidad por paso de decodificacion y el consumo de memoria se mantienen aproximadamente constantes aunque el documento crezca, lo que elimina el escalado cuadratico de la atencion y permite procesar documentos de horizonte ilimitado dentro de una ventana de contexto finita.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO: esos datos figuran como no disponibles. Si se documenta que el modelo admite entrenamiento con la libreria ms-swift (community de ModelScope) y que existe soporte de inferencia en vLLM y SGLang. El ejemplo de carga en Transformers indica ejecucion en precision bfloat16 y requiere `trust_remote_code=True`.

## Capacidades

- Parseo de documentos a partir de imagenes, con salida de texto estructurado por pagina (marcas `<PAGE>`).
- Inferencia multipagina en una sola peticion (`infer_multi`), lo que permite aprovechar contexto entre paginas.
- Parseo de documentos de longitud muy elevada (decenas y cientos de paginas) con latencia y memoria acotadas gracias a SR-SWA.
- Soporte multilingue declarado en los metadatos (sin listado de idiomas).
- Capacidad de vision-language: procesamiento conjunto de imagenes y texto.
- Integracion con Transformers (nativo) y con SGLang (recomendado para servir); soporte adicional de vLLM segun el historial de releases.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- Digitalizacion de archivos historicos y expedientes: el modelo procesa lotes de paginas escaneadas en una sola llamada (`infer_multi`) y mantiene un coste de memoria acotado, lo que resulta adecuado para fondos documentales de cientos de paginas.
- Extraccion de contenido de informes financieros o memorandos anuales: el parseo con contexto entre paginas permite mantener coherencia en tablas y anexos que se extienden a lo largo del documento.
- Procesamiento de expedientes legales o administrativos: la ventana de referencias fija evita que la latencia crezca con la longitud del expediente, lo que facilita el uso en flujos de revision documental por lotes.
- Alimentacion de pipelines RAG sobre documentos escaneados: el texto extraido por pagina puede indexarse para busqueda semantica, con la ventaja de que el modelo soporta varios idiomas.
- Servicio de OCR como API: la model card recomienda SGLang para servir, y el historial de releases documenta soporte de vLLM, lo que permite desplegar el modelo como endpoint HTTP para aplicaciones de terceros.
- Revision de contratos y formularios multipagina: la salida estructurada con marcas `<PAGE>` facilita mapear cada fragmento de texto a su pagina de origen para tareas de validacion.
- Procesamiento de publicaciones cientificas o libros tecnicos: el modelo esta disenado para documentos extremadamente largos (benchmark MarathonDocBench), un escenario habitual en bibliotecas digitales.

## Benchmarks y rendimiento

La model card afirma alcanzar estado del arte en benchmarks de documentos largos, en concreto MPDocBench (decenas de paginas) y MarathonDocBench (cientos de paginas), pero no se han proporcionado cifras numericas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en cifras oficiales. Con 3,34 mil millones de parametros, en bfloat16 los pesos ocupan aproximadamente 6,7 GB, a lo que hay que sumar la memoria de activaciones y del procesador de vision; el repo completo ocupa 6,9 GB.
- GPU recomendadas: el ejemplo oficial de Transformers se ha probado en una NVIDIA A800-80GB. No se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible (no se documenta; por tamano de pesos seria plausible en GPU de 16-24 GB en bfloat16 o cuantizado, pero no hay confirmacion oficial).
- Opciones de despliegue: Transformers (nativo, para pruebas rapidas), SGLang (recomendado para servir) y vLLM (soporte anunciado en el historial de releases). No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras. La model card senala que SR-SWA mantiene la latencia por paso de decodificacion y la memoria casi constantes con independencia de la longitud del documento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-OCR-2 (Baidu) | 3,34 mil millones | No disponible en cifras; horizonte ilimitado via SR-SWA | Vision-language OCR con atencion de ventana deslizante dispersa | MIT | Hugging Face, ModelScope, Baidu AI Cloud, demo en Spaces |
| DeepSeek-OCR | no disponible | no disponible | OCR vision-language | no disponible | Repositorio publico de DeepSeek |
| Unlimited-OCR 1.0 (Baidu) | no disponible | no disponible | Version previa del mismo linaje | no disponible | GitHub (rama UnlimitedOCR1.0) |

La model card situa a Unlimited-OCR-2 como continuacion de DeepSeek-OCR y de la propia version 1.0 de Unlimited-OCR. No se aportan cifras comparativas de parametros, contexto o rendimiento para los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo de vision-language, la extraccion de texto puede contener errores no verificados, especialmente en documentos de baja calidad.
- Limitaciones de contexto o idioma: los metadatos declaran soporte multilingue pero no enumeran los idiomas cubiertos ni su calidad relativa.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; aun asi, debe revisarse la licencia de los datos de entrenamiento, que no se detalla.
- Requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar dicho codigo antes de desplegarlo en produccion.
- El ejemplo oficial se ha probado unicamente con versiones concretas de dependencias (Python 3.10, `torch==2.13.0`, `transformers==4.52.1`, `tokenizers==0.21.4`, `huggingface-hub==0.36.0`); otras combinaciones pueden no funcionar.
- El repositorio de Hugging Face indicado (Mymovies72/Unlimited-OCR-2) registra 0 descargas y 0 likes, y la model card apunta a los repositorios oficiales de Baidu; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/Mymovies72/Unlimited-OCR-2
- Hugging Face (repositorio oficial citado en la model card): https://huggingface.co/baidu/Unlimited-OCR-2
- GitHub: https://github.com/baidu/Unlimited-OCR
- GitHub (version 1.0): https://github.com/baidu/Unlimited-OCR/tree/UnlimitedOCR1.0
- Paper (Unlimited OCR 2): https://arxiv.org/abs/2610.39308
- Paper (Unlimited-OCR 1.0): https://arxiv.org/abs/2606.23050
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/baidu/Unlimited-OCR-2
- Demo en Hugging Face Spaces (version 1.0): https://huggingface.co/spaces/baidu/Unlimited-OCR
- ModelScope: https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR-2
- ModelScope (version 1.0): https://modelscope.cn/models/PaddlePaddle/Unlimited-OCR
- Documentacion de Baidu Cloud: https://cloud.baidu.com/doc/OCR/s/fmr1p39gb
- Consola TextMind (Baidu AI Cloud): https://console.bce.baidu.com/textmind/application/textParser
- ms-swift (entrenamiento): https://github.com/modelscope/ms-swift
- vLLM: https://github.com/vllm-project/vllm
- DeepSeek-OCR (referencia citada): https://github.com/deepseek-ai/DeepSeek-OCR
