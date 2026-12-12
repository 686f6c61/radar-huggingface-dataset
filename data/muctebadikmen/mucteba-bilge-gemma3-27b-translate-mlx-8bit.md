# muctebadikmen/Mucteba-Bilge-gemma3-27b-translate-MLX-8bit

## Resumen

Mucteba-Bilge-gemma3-27b-translate-MLX-8bit es una conversión de terceros al formato MLX en 8 bits del modelo BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del estado turco). El modelo original parte de Gemma 3 27B de Google y ha sido sometido a un entrenamiento continuado en turco para especializarse en traducción bidireccional inglés-turco, con el objetivo declarado de preservar nombres propios y contexto cultural.

Esta variante concreta, publicada por el usuario muctebadikmen, no reentrena los pesos: únicamente los cuantiza a 8 bits para su uso en Apple Silicon mediante la librería MLX y en LM Studio. Además, elimina la torre de visión del modelo original y redefine la arquitectura como `gemma3_text`, por lo que se trata de un modelo exclusivamente de texto. El resultado ocupa aproximadamente 28,7 GB en disco (repositorio de 57,4 GB por incluir múltiples artefactos) y conserva los 27.009.346.304 parámetros del modelo base.

Su relevancia es acotada pero clara: ofrece una vía práctica para ejecutar un modelo de traducción especializado de 27B en hardware Apple Silicon sin necesidad de GPUs dedicadas, con cuantización de 8 bits que mantiene una calidad razonable. Al ser una conversión no oficial, no cuenta con validación por parte del organismo que creó el modelo original, y su adopción debe considerar tanto las condiciones de la licencia Gemma como los términos adicionales de TÜBİTAK Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante `gemma3_text` sin torre de visión) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base podría admitir otras, no confirmado |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Gemma Terms of Use + Gemma Prohibited Use Policy + términos adicionales de TÜBİTAK Bilge |
| Formato de pesos | safetensors en formato MLX (8-bit), compatible con LM Studio y mlx-lm |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 27B, un transformer decoder-only denso de Google. Sobre esa base, TÜBİTAK BİLGEM realizó un entrenamiento continuado en turco orientado a traducción, según indica la model card del modelo original. Esta conversión MLX no altera los pesos más allá de la cuantización a 8 bits: no hay reentrenamiento, ajuste fino ni modificación de los datos de entrenamiento. La model card no detalla el volumen de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original.

La innovación técnica de esta variante es puramente de despliegue: la conversión a MLX 8-bit permite ejecutar el modelo en Apple Silicon, y la redefinición como `gemma3_text` (con ajustes en `config.json`, `tokenizer_config.json` y nombres de pesos) lo hace compatible con LM Studio. Se ha eliminado explícitamente la entrada de imagen del modelo original, por lo que no hay capacidades multimodales. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción bidireccional inglés-turco, con instrucciones de sistema y usuario específicas para preservar nombres propios y contexto cultural.
- Generación de texto general heredada de Gemma 3 27B (el modelo base es un LLM de propósito general).
- Soporte de prompt de sistema y plantilla de instrucciones oficial (`You are a helpful assistant.` + instrucción de traducción).
- Ejecución local en Apple Silicon mediante MLX y en LM Studio.
- No dispone de capacidades de visión (la torre de imagen fue eliminada en esta conversión).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información proporcionada.
- Capacidades multilingües limitadas a turco e inglés según los metadatos; no se confirman otros idiomas.

## Casos de uso

- Traducción de documentación técnica EN→TR: el modelo puede procesar segmentos con instrucciones explícitas y temperatura 0 para obtener salidas reproducibles, adecuado para localizar manuales y guías manteniendo terminología.
- Localización de contenido cultural: al estar entrenado para preservar nombres propios y contexto cultural, resulta útil en la traducción de textos literarios, periodísticos o de marketing donde la fidelidad cultural importa.
- Traducción en flujos de trabajo sobre macOS: gracias al formato MLX 8-bit, se puede integrar en scripts locales con `mlx-lm` para traducir lotes de textos sin depender de servicios en la nube.
- Prototipado en LM Studio: investigadores pueden cargar el modelo en la interfaz de chat de LM Studio para evaluar calidad de traducción antes de comprometerse con un despliegue mayor.
- Asistencia a traductores profesionales: como borrador inicial de traducciones EN↔TR que luego un humano revisa, aprovechando la ventana de contexto del modelo base (no confirmada) para párrafos largos.
- Investigación en traducción automática: sirve como punto de comparación para estudiar el efecto de la cuantización 8-bit frente al modelo original en tareas de traducción turco-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo se cargó en LM Studio y tradujo un texto EN→TR con temperatura 0, sin que se realizara una medición exhaustiva de calidad.

## Requisitos de hardware

- VRAM/espacio estimado: aproximadamente 28,7 GB en disco para los pesos en 8 bits; en Apple Silicon se comparte memoria unificada, por lo que se recomienda al menos 32 GB de RAM unificada para cargar el modelo con holgura.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 con memoria unificada suficiente); el formato MLX está optimizado para estos chips. No es un formato pensado para GPUs NVIDIA.
- ¿Cabe en GPU consumer? En el ecosistema Apple, sí en equipos con 32 GB o más de memoria unificada; no se documenta compatibilidad con GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: `mlx-lm` (CLI y API Python) y LM Studio. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mucteba-Bilge-gemma3-27b-translate-MLX-8bit (esta ficha) | 27,0 B | No disponible | tr, en | Gemma + términos Bilge | MLX 8-bit |
| BILGEM-AI/Bilge-gemma3-27b-translate (original) | 27,0 B | No disponible | tr, en | Gemma + términos Bilge | safetensors (completo) |
| Gemma 3 27B (Google) | 27,0 B | No disponible | Multilingüe | Gemma | safetensors, GGUF, etc. |
| Otros modelos de traducción EN↔TR de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con alternativas especializadas en traducción turco-inglés no está disponible en la información proporcionada. Frente al modelo original, esta variante sacrifica la entrada de imagen y aplica cuantización 8-bit a cambio de ejecución local en Apple Silicon.

## Limitaciones y advertencias

- Conversión de terceros: no ha sido creada, probada ni aprobada por TÜBİTAK BİLGEM; la calidad puede diferir del modelo original.
- Cuantización 8-bit: puede introducir degradación en la calidad de traducción respecto a los pesos completos, no medida en la información disponible.
- Sin capacidades de visión: la torre de imagen fue eliminada en esta conversión.
- Riesgo de alucinación y errores: la model card advierte que las salidas pueden contener errores y no deben usarse en decisiones críticas sin supervisión experta.
- Sesgos: no documentados en la información proporcionada; al derivar de Gemma 3 y de un entrenamiento continuado en turco, pueden heredarse sesgos del corpus original.
- Restricciones de licencia: se aplican los Gemma Terms of Use, la Gemma Prohibited Use Policy y los términos adicionales de TÜBİTAK Bilge (`LICENSE`, `NOTICE`, `BILGE_ADDITIONAL_TERMS.txt`, `prohibited_use_policy.md`, `TRADEMARK.md`); es imprescindible revisarlos antes de cualquier uso comercial.
- Idiomas limitados: solo turco e inglés confirmados; no se garantiza calidad en otros idiomas.
- Longitud de contexto no confirmada en la información proporcionada; conviene verificarla en el `config.json` del repositorio.
- Compatibilidad de despliegue restringida al ecosistema MLX/LM Studio; no hay soporte confirmado para vLLM, llama.cpp u Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muctebadikmen/Mucteba-Bilge-gemma3-27b-translate-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- TÜBİTAK BİLGEM: https://www.bilge.gov.tr
- Política de atribución y nombres Bilge: https://bilge.gov.tr/license
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
