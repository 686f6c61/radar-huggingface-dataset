# kaptionai/VoxNexus-MT-0.6B-GGUF

## Resumen

VoxNexus-MT-0.6B es un modelo de traducción automática de aproximadamente 631 millones de parámetros, distribuido originalmente por VoxNexus (marca de CYBERNEXUS TECHNOLOGY PTE. LTD.) y derivado de la familia Gemma de Google, tal como se desprende de la inclusión de los términos de uso de Gemma en su licencia. El repositorio que nos ocupa, `kaptionai/VoxNexus-MT-0.6B-GGUF`, no es un modelo nuevo ni un fine-tuning: es una copia byte a byte del fichero `VoxNexus-MT-0.6B-Q4_0.gguf` publicado por el autor original, empaquetada por Kaption para su uso en traducción en dispositivo (on-device).

La relevancia de este repositorio es, por tanto, la de un artefacto de distribución: ofrece pesos en formato GGUF cuantizados a Q4_0 (362.850.848 bytes, unos 0,36 GB) listos para su ejecución en entornos con recursos limitados, como aplicaciones de escritorio o móviles que necesitan traducción local sin depender de la nube. El modelo base es de tipo "base" (etiqueta `base_model` apuntando a sí mismo en el repo original), sin información pública sobre su proceso de alineación.

La información disponible es muy escasa: la model card no documenta arquitectura, datos de entrenamiento, idiomas soportados ni resultados de benchmarks. Todo lo que se detalla a continuación se limita a lo verificable en los metadatos y en el contenido citado del README, y se marca explícitamente como "no disponible" aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Gemma, segun los terminos de uso incluidos) |
| Parametros totales | 630.868.608 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | VoxNexus MT Community License 1.0 + Gemma Terms of Use |
| Formato de pesos | GGUF (fichero `VoxNexus-MT-0.6B-Q4_0.gguf`, 362.850.848 bytes) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. La unica pista es la inclusion de los Gemma Terms of Use en la licencia, lo que sugiere que el modelo deriva de la familia Gemma de Google, pero no se especifica la variante, el numero de capas, la dimension del modelo ni el tipo de atencion. Tampoco consta si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO o instruccion. El repositorio se limita a declarar que los pesos son una copia sin modificar ("byte-identical copy") del fichero Q4_0 original, con SHA-256 `8e5bb02399d158d5d4ddf0f9a705115b60d8c2af4f301de43d2bcea7e2b9cd97`. No se ha realizado re-cuantizacion, recorte ni conversion de los pesos.

## Capacidades

- Traduccion automatica: el pipeline declarado en Hugging Face es `translation`, por lo que la funcion principal del modelo es la traduccion entre idiomas.
- Ejecucion local en dispositivo: el formato GGUF Q4_0 y el tamano reducido (unos 0,36 GB) permiten inferencia en CPU y en hardware de gama baja.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el formato es compatible con los endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se especifican los pares de idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion en dispositivo para aplicaciones moviles: al pesar unos 0,36 GB en Q4_0, el modelo puede integrarse en apps Android o iOS que necesiten traducir texto sin conexion, evitando enviar contenido del usuario a servidores externos.
- Traduccion de documentos ofimicos en escritorio: integrado en herramientas de escritorio mediante llama.cpp u Ollama, permite traducir parrafos o documentos completos localmente, con la ventaja de privacidad que supone no salir de la maquina del usuario.
- Procesamiento por lotes en entornos con CPU: para pipelines que traduzcan grandes volumenes de texto sin GPU, el modelo puede ejecutarse en servidores modestos y escalar horizontalmente con varias instancias.
- Traduccion de subtitulos y transcripciones: en combinacion con un motor de reconocimiento de voz local, el modelo puede traducir transcripciones en tiempo casi real en un flujo completamente offline.
- Prototipado rapido de funciones de traduccion: gracias a su tamano reducido, es util para validar una funcionalidad de traduccion en un producto antes de invertir en un modelo mayor o en una API de pago.
- Traduccion de contenido web en el navegador o en extensiones: con un runtime GGUF embebido (por ejemplo, via WebAssembly), puede ofrecer traduccion de paginas sin depender de servicios externos.
- Uso educativo y de investigacion: sirve como caso de estudio de modelos de traduccion pequenos cuantizados y de las restricciones de licencia asociadas a derivados de Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de BLEU, COMET, MMLU ni de ningun otro conjunto de evaluacion, ni comparaciones con modelos de traduccion de tamano similar.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_0 ocupa 362.850.848 bytes (unos 0,36 GB); con overhead de contexto y runtime, cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; modelos como RTX 3060, RTX 4060 o superiores no suponen ningun reto. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPUs y en dispositivos moviles de gama media.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` sugiere uso con los endpoints de Hugging Face. No consta soporte verificado de vLLM o TGI para este fichero.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que no es posible establecer una comparativa cuantitativa fiable. A continuacion se comparan unicamente caracteristicas verificables de formato y licencia con alternativas de traduccion de tamano similar, marcando como "no disponible" los datos que no constan.

| Modelo | Parametros | Contexto | Licencia | Formato | Datos de rendimiento |
|---|---|---|---|---|---|
| VoxNexus-MT-0.6B (este repo) | 630.868.608 | no disponible | VoxNexus MT Community 1.0 + Gemma Terms | GGUF Q4_0 | no disponible |
| Helsinki-NLP/opus-mt-* | ~70-300 M (segun par) | ~512 tokens (tipico) | CC-BY-4.0 (habitual) | safetensors / PyTorch | BLEU publicados por el autor |
| NLLB-200-distilled-600M | ~600 M | 512 tokens | CC-BY-NC-4.0 | safetensors / PyTorch | BLEU/COMET publicados por Meta |
| M2M100-418M | ~418 M | 1024 tokens | MIT | safetensors / PyTorch | metricas publicadas por Meta |

La comparativa debe tomarse con cautela: los datos de los modelos alternativos provienen de sus fichas publicas y no se han verificado contra este repositorio. La principal diferencia practica es la licencia restrictiva de VoxNexus frente a las licencias mas permisivas de las alternativas citadas.

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial gratuito esta limitado a organizaciones con ingresos anuales de hasta 1.000.000 USD y requiere registro previo en https://voxnexus.ai/community-license/register. Las organizaciones mayores necesitan una licencia Enterprise (partner@voxnexus.ai).
- Cumplimiento obligatorio de la Gemma Prohibited Use Policy: el uso debe respetar las politicas de uso prohibido de Gemma.
- Idiomas no documentados: se desconoce que pares de idiomas cubre el modelo y con que calidad, lo que impide garantizar su idoneidad para un caso concreto sin evaluacion previa.
- Riesgo de alucinacion: no hay informacion sobre el proceso de alineacion ni sobre evaluaciones de fidelidad; en traduccion, esto puede manifestarse como omisiones, adiciones o cambios de sentido.
- Sesgos: no disponibles; al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, culturales o dialectales.
- Contexto limitado o desconocido: no se especifica la longitud maxima de contexto, lo que supone un riesgo en la traduccion de documentos largos.
- Este repositorio es una copia no oficial: aunque los pesos son identicos al original, la responsabilidad de soporte y actualizaciones recae en el autor original, no en Kaption.
- VoxNexus y Google no respaldan a Kaption, segun el propio aviso del README.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kaptionai/VoxNexus-MT-0.6B-GGUF
- Repositorio original del modelo: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B-GGUF
- Revision original citada: https://huggingface.co/voxnexusai/VoxNexus-MT-0.6B-GGUF/tree/a61ddc99b6387b86324195b47aae6de5e6f3f857
- Registro de licencia comunitaria: https://voxnexus.ai/community-license/register
- Terminos de uso de Gemma: https://gemma.ai/resources/terms
- Contacto para licencia Enterprise: partner@voxnexus.ai
