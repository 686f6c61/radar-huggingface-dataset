# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen
Qwen3.6-27B-abliterated-4bit-mlx es una version cuantizada en 4 bits y empaquetada para Apple Silicon (framework MLX) de una variante "abliterated" del modelo Qwen3.6 de 27.000 millones de parametros. El trabajo de abliteracion, que elimina la direccion interna de rechazo del modelo, fue realizado por huihui-ai; divinetribe solo ha llevado a cabo la conversion y cuantizacion a 4 bits para su uso en MacBooks y equipos con chip de la serie M.

El modelo hereda las capacidades conversacionales y de generacion de texto de Qwen3.6, orientado a inferencia local sin dependencia de la nube ni de claves de API. Con un tamano de repositorio de 15,2 GB, esta pensado para ejecutarse con comodidad en un Mac con 32 GB de memoria unificada, lo que lo convierte en una opcion atractiva para desarrolladores que desean un modelo grande de calidad local en hardware de consumo Apple.

Su relevancia actual radica en que ofrece una variante sin filtros de rechazo de un modelo de 27B, en un formato ligero y optimizado para inferencia on-device en Apple Silicon, dentro del ecosistema mlx-lm y de la pila claude-code-local del autor. Es importante subrayar que la abliteracion no mejora las capacidades del modelo base; solo modifica la tendencia a rechazar peticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.6 / `qwen3_5`) |
| Parametros totales | 27B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo es una conversion a formatos MLX de tipo safetensors, realizada con mlx-lm, de huihui-ai/Huihui-Qwen3.6-27B-abliterated, que a su vez deriva de Qwen3.6-27B (identificador interno `qwen3_5`). La cuantizacion es de 4 bits con tamano de grupo 64, lo que reduce el peso a unos 15,2 GB, optimo para Apple Silicon con 32 GB de memoria unificada. No hay informacion en la model card sobre el proceso de entrenamiento original, numero de tokens, composicion del dataset ni uso de tecnicas de alineacion como RLHF o DPO.

La unica modificacion respecto al modelo base es la abliteracion realizada por huihui-ai, que identifica y elimina la direccion de rechazo en el espacio de activaciones del modelo. Este procedimiento no reentrena ni anade capacidades, unicamente suprime la respuesta de negativa ante peticiones que el modelo original rechazaria. No se han documentado innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo, heredado del modelo base Qwen3.6 (no detallado en la model card).
- Inferencia local en Apple Silicon sin conexion a la nube ni claves API.
- Supresion de la direccion de rechazo (abliteration), lo que reduce las negativas ante peticiones benignas pero controvertidas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: parcialmente implicito por su uso en claude-code-local, pero no documentado como caracteristica oficial.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo think): no disponible.

## Casos de uso
- Asistente de codigo local en MacBook: integrable en la pila claude-code-local, que expone una API compatible con Anthropic sobre MLX, permitiendo ejecutar un modelo de 27B en local sin conexion.
- Desarrollo sin conexion en entornos aislados: al no requerir API externa, es adecuado para trabajo en aviones, redes restringidas o entornos con requisitos de privacidad.
- Prototipado de aplicaciones de chat en Apple Silicon: uso con mlx-lm para generar respuestas rapidas en prototipos internos sin costes de API.
- Investigacion sobre alineacion y abliteration: comparar el comportamiento con y sin direccion de rechazo del mismo modelo base para estudiar sesgos de seguridad.
- Agentes autonomos locales que requieren tolerancia a peticiones limite, siempre que se gestionen con salvaguardas externas.
- Escenarios de generacion creativa o redaccion que frecuentemente topan con rechazos excesivos en modelos alineados comercialmente.
- Pruebas de estres de modelos en produccion local para evaluar robustez conversacional con hardware de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: ~15,2 GB de pesos en 4 bits; se recomienda un Mac con al menos 32 GB de memoria unificada para dejar margen al contexto y al sistema.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4 con 32 GB o mas). No es compatible directamente con GPUs NVIDIA al estar en formato MLX.
- Cabida en consumer GPU: si, en Macs de 32 GB; no aplica a GPUs NVIDIA sin reconversion.
- Opciones de despliegue: mlx-lm (libreria oficial para MLX), servidor MLX-native de claude-code-local, cualquier runtime compatible con MLX en Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Qwen3.6-27B-abliterated-4bit-mlx | 27B | no disponible | 4-bit MLX | apache-2.0 | Hugging Face |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated | 27B | no disponible | sin cuantizar (base) | apache-2.0 (segun base) | Hugging Face |
| Qwen3.6-27B original | 27B | no disponible | multiples | Qwen license | Hugging Face |

No se dispone de datos de benchmark ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteracion suprime la direccion de rechazo; el modelo puede responder a peticiones que otros modelos rechazarian, con implicaciones eticas y legales para quien lo despliegue.
- No es una mejora de capacidades: el conocimiento y desempeno son los del Qwen3.6-27B base.
- Riesgo de alucinacion inherente a modelos de lenguaje de 27B sin datos de evaluacion publicados.
- Soporte exclusivo en ingles declarado; el multilingue no esta garantizado.
- Formato MLX: no ejecutable directamente en GPU NVIDIA o CPUs x86 sin conversion previa.
- Licencia apache-2.0 aparente, pero la model card indica que el uso queda sujeto a la licencia upstream de Qwen; verificar antes de uso comercial.
- Longitud de contexto no disponible; puede ser insuficiente para tareas de contexto muy largo.
- El recuento de parametros no esta verificado oficialmente (la propia model card lo advierte).

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Repositorio MLX: https://github.com/ml-explore/mlx
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Coleccion Abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil GitHub: https://github.com/nicedreamzapp
