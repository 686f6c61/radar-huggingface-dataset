# h4ruka/Vega-31B-it-v2-SimPO-GGUF

## Resumen

Vega-31B-it-v2-SimPO-GGUF es la version cuantizada en formato GGUF del modelo h4ruka/Vega-31B-it-v2-SimPO, un modelo de lenguaje de aproximadamente 30,7 mil millones de parametros afinado con SimPO (Simple Preference Optimization) por el autor h4ruka. Esta publicacion concreta contiene unicamente cuantizaciones de texto, con la torre de vision eliminada, y esta orientada a casos de uso conversacionales en japones, con enfasis declarado en roleplay.

El modelo deriva de una arquitectura de la familia Gemma (etiquetada como "gemma4" en los tags de la model card) y se distribuye bajo la licencia Gemma. El repositorio ofrece cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0) pensados para distintos presupuestos de VRAM, desde una unica GPU de 24 GB hasta configuraciones multi-GPU o de memoria unificada.

Su relevancia practica radica en que permite ejecutar localmente un modelo de ~31B con cuantizacion de 4 a 8 bits en hardware de consumo o semiprofesional, manteniendo la fidelidad del ajuste SimPO del modelo base. No se dispone de informacion detallada sobre el dataset de entrenamiento, la longitud de contexto ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetada como "gemma4" en los tags; derivada de la familia Gemma) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (18,69 GB), Q5_K_M (21,85 GB), Q6_K (25,20 GB), Q8_0 (32,64 GB) |
| Idiomas soportados | Japones (tag "japanese"); resto no disponible |
| Licencia | Gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Los tags indican "gemma4", lo que sugiere que se trata de un modelo derivado de la arquitectura Gemma de Google, pero no se confirman detalles como el tipo de atencion, la composicion de capas ni si incorpora mecanismos como atencion lineal o decodificacion especulativa.

El sufijo "SimPO" del nombre indica que el modelo base fue afinado mediante Simple Preference Optimization, una tecnica de alineacion por preferencias que no requiere un modelo de recompensa separado. Esta publicacion es una cuantizacion del modelo base ya afinado; la model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. La cuantizacion excluye explicitamente la torre de vision, por lo que el resultado es un modelo solo de texto.

## Capacidades

- Generacion de texto conversacional en japones, con enfasis en roleplay segun los tags del modelo.
- Conversaciones multi-turno (tag "conversational").
- Generacion de texto general (pipeline text-generation).
- No se indica soporte de tool calling / function calling en la informacion disponible.
- No se indica soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: solo se declara japones; el resto no disponible.
- Vision: la torre de vision ha sido eliminada en esta version GGUF, por lo que no hay capacidades visuales.
- No se mencionan modos especiales (thinking, audio) en la informacion disponible.

## Casos de uso

- Roleplay y personajes conversacionales en japones: el modelo esta etiquetado explicitamente para roleplay y conversacion, por lo que es adecuado para chatbots de personajes o simulaciones de dialogo en japones ejecutadas localmente con cuantizacion Q4_K_M o Q5_K_M.
- Asistente conversacional privado en japones: al ejecutarse en local con llama.cpp u Ollama, permite desplegar un asistente de ~31B sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de texto creativo en japones: la combinacion de un modelo de 31B afinado con SimPO y cuantizacion Q6_K o Q8_0 permite generar narrativa y ficcion con mayor fidelidad que cuantizaciones de 4 bits.
- Prototipado de aplicaciones conversacionales: el formato GGUF y la compatibilidad con endpoints permiten integrar el modelo en pipelines de desarrollo y pruebas antes de escalar a infraestructura mayor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cuatro niveles de cuantizacion, lo que facilita medir el compromiso entre calidad y VRAM en un mismo modelo para elegir la variante optima en produccion.
- Despliegue en hardware de consumo: la variante Q4_K_M (18,69 GB) cabe en una GPU de 24 GB con contexto generoso, permitiendo ejecutar un modelo de ~31B en equipos de escritorio con RTX 4090 o similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion:
  - Q4_K_M: 18,69 GB de pesos; recomendada para una unica GPU de 24 GB con contexto amplio.
  - Q5_K_M: 21,85 GB de pesos; indicada para GPU de 24 GB o memoria unificada de 32 GB.
  - Q6_K: 25,20 GB de pesos; cabe en 2x T4 (32 GB de VRAM) con cache KV en FP16.
  - Q8_0: 32,64 GB de pesos; referencia casi sin perdida de 8 bits.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; 2x T4 (32 GB) para Q6_K; configuraciones de mayor VRAM o memoria unificada de 32 GB para Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; no cabe en GPUs de 16 GB o menos con estas cuantizaciones.
- Opciones de despliegue: formato GGUF, compatible con llama.cpp, Ollama y otros runners GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables explicitos en la informacion proporcionada. Como referencia estructural, se puede comparar con el propio modelo base y con otras variantes del mismo:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| h4ruka/Vega-31B-it-v2-SimPO (base) | ~30,7B | No disponible | Safetensors | Gemma | Incluye torre de vision; referencia completa |
| Vega-31B-it-v2-SimPO-GGUF (Q4_K_M) | ~30,7B | No disponible | GGUF | Gemma | 18,69 GB, solo texto |
| Vega-31B-it-v2-SimPO-GGUF (Q8_0) | ~30,7B | No disponible | GGUF | Gemma | 32,64 GB, casi sin perdida |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar orientado a roleplay y japones, puede presentar sesgos propios de los datos de entrenamiento del modelo base.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; como todo modelo generativo de ~31B, existe riesgo de alucinacion, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: solo se declara soporte de japones; el rendimiento en otros idiomas no esta documentado. La longitud de contexto no se especifica.
- Restricciones de licencia: se distribuye bajo licencia Gemma, que impone condiciones de uso (incluidas obligaciones de atribucion y restricciones de uso aceptable) que deben revisarse antes de un uso comercial.
- La cuantizacion elimina la torre de vision, por lo que no debe esperarse ninguna capacidad multimodal en esta version.
- Las cuantizaciones de 4 bits pueden degradar la calidad respecto al modelo base; para tareas sensibles se recomienda Q6_K o Q8_0 si la VRAM lo permite.
- No se dispone de informacion sobre el proceso de entrenamiento ni de evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/h4ruka/Vega-31B-it-v2-SimPO-GGUF
- Modelo base: https://huggingface.co/h4ruka/Vega-31B-it-v2-SimPO
