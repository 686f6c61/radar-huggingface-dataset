# mradermacher/Qwen4-35B-A3B-Uncensored-RP-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-RP-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generadas por mradermacher a partir del modelo base Shifusen/Qwen4-35B-A3B-Uncensored-RP. El nombre sugiere una arquitectura Mixture of Experts (MoE) con aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token, orientada a role-play y conversación sin filtros de contenido (uncensored). Sin embargo, los datos reales de safetensors del repositorio indican 446.571.248 parámetros, una cifra muy inferior a la que sugiere el nombre, lo que apunta a una discrepancia entre la denominación del modelo y su contenido real o a un error en los metadatos publicados.

El modelo se distribuye exclusivamente como cuantizaciones GGUF (x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 e IQ4_XS), lo que lo hace apto para inferencia local con llama.cpp y derivados. El tamaño total del repositorio es de 0,6 GB, coherente con un modelo de menos de 500 millones de parámetros cuantizado, y no con un MoE de 35B.

La relevancia de esta ficha es limitada: el repositorio no incluye model card detallada, no declara licencia, idiomas ni pipeline, y no cuenta con descargas ni likes en el momento de la consulta. Se trata, por tanto, de una publicación de cuantización derivada sin documentación técnica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere MoE, no confirmado) |
| Parametros totales | 446.571.248 (según safetensors del repo); el nombre indica 35B, dato no verificado |
| Parametros activos | no disponible (el nombre sugiere A3B, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo original era hf (convert_type: hf) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base. El nombre "Qwen4-35B-A3B" sugiere un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, siguiendo la convención de la familia Qwen3-30B-A3B, pero no hay confirmación en la información proporcionada. El sufijo "Uncensored-RP" indica un ajuste fino orientado a role-play sin censura, presumiblemente mediante fine-tuning supervisado o preferencias sobre el modelo base, aunque no se documenta el proceso.

Los metadatos de conversión (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`) confirman que mradermacher partió de pesos en formato Hugging Face y aplicó cuantización estática con llama.cpp. No se especifican tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional orientada a role-play (RP), según el nombre del modelo.
- Modo "uncensored": presumiblemente sin las restricciones de rechazo típicas de modelos alineados, aunque no se documenta el alcance.
- No se confirma soporte de tool calling, function calling ni razonamiento multi-paso.
- No se confirma capacidad multilingüe ni se listan idiomas.
- No se confirman capacidades de visión, audio ni modo thinking.
- Compatible con inferencia local vía llama.cpp y frontends derivados (Ollama, LM Studio, koboldcpp) al distribuirse en GGUF.

## Casos de uso

- Role-play conversacional local: el modelo está etiquetado como RP y se distribuye en GGUF, por lo que puede ejecutarse en equipos de consumo con llama.cpp para sesiones de rol sin conexión.
- Experimentación con modelos sin censura: útil para investigadores que estudian el comportamiento de modelos "abliterated" o "uncensored" en entornos controlados.
- Pruebas de cuantización: el repositorio ofrece doce variantes de cuantización (de Q2_K a f16), lo que permite evaluar el impacto de la compresión en la calidad de generación sobre un mismo modelo.
- Prototipado de chatbots locales: al ocupar 0,6 GB el repo completo, es viable desplegarlo en portátiles modestos para demos de conversación.
- Evaluación de la discrepancia nombre/contenido: caso de estudio sobre la importancia de verificar metadatos (446M reales frente a 35B en el nombre) antes de integrar un modelo en producción.
- Fine-tuning posterior: al ser un modelo pequeño en parámetros reales, puede servir como base para ajustes ligeros en tareas de RP específicas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M para los 446M parámetros reales; en f16, alrededor de 0,9 GB. Si el modelo fuera realmente un MoE de 35B, los requisitos serían muy superiores (aproximadamente 20-24 GB en Q4_K_M), pero los datos del repo no lo respaldan.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones pequeñas; RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, koboldcpp, text-generation-webui. No se recomienda vLLM ni TGI para GGUF de este tamaño.
- Latencia y throughput: no disponibles; en CPU debería ser interactivo dado el reducido número de parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-RP-GGUF (este) | 446M reales (nombre indica 35B) | no disponible | no disponible | GGUF | Cuantización estática de un modelo RP sin documentación |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30B (MoE, 3B activos) | no disponible | no disponible | GGUF | Cuantización de un Qwen3-30B-A3B abliterated; misma familia de origen y mismo cuantizador |
| Qwen3-30B-A3B (original) | 30B (MoE, 3B activos) | 128K (según familia Qwen3) | Apache 2.0 (según familia Qwen3) | safetensors | Modelo base oficial de referencia |

La comparación directa es difícil porque el modelo de esta ficha no documenta parámetros, contexto ni licencia, y sus metadatos reales contradicen el nombre. Los datos de Qwen3-30B-A3B se ofrecen como referencia de la familia que el nombre evoca, no como confirmación de arquitectura.

## Limitaciones y advertencias

- Discrepancia crítica entre el nombre (35B-A3B) y los parámetros reales en safetensors (446M): no debe asumirse que el modelo tiene la capacidad que sugiere su denominación.
- Ausencia total de model card técnica: sin información sobre entrenamiento, datos, alineación ni evaluación.
- Licencia no declarada: no se puede garantizar el uso comercial; contactar con el autor antes de cualquier despliegue en producción.
- Modelo "uncensored": riesgo elevado de generar contenido inapropiado, ofensivo o dañino; requiere moderación externa si se expone a usuarios.
- Riesgo de alucinación no evaluado; sin benchmarks publicados.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano.
- Repositorio sin descargas ni likes: sin validación comunitaria de calidad.
- El modelo base (Shifusen/Qwen4-35B-A3B-Uncensored-RP) no está verificado en la información disponible; la cadena de procedencia es opaca.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-RP-GGUF
- Modelo base referenciado: https://huggingface.co/Shifusen/Qwen4-35B-A3B-Uncensored-RP
- Perfil del cuantizador en Hugging Face: https://huggingface.co/mradermacher
- GitHub del cuantizador: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de cuantización previa similar: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Perfil en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
