# Drag0n66/gpt-oss-120b

## Resumen

gpt-oss-120b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, disenado para razonamiento avanzado, tareas agenticas y casos de uso generales de produccion. Se trata de un transformer con arquitectura Mixture-of-Experts (MoE) de 117.000 millones de parametros totales y 5.100 millones de parametros activos por token, lo que permite ejecutarlo en una unica GPU de 80 GB (NVIDIA H100 o AMD MI300X) gracias a la cuantizacion MXFP4 de los pesos del MoE.

El modelo forma parte de la serie gpt-oss junto con la variante menor gpt-oss-20b (21.000 millones de parametros, 3.600 millones activos). Ambos fueron entrenados con el formato de respuesta harmony de OpenAI, que es obligatorio para un funcionamiento correcto. Incluye capacidades nativas de function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas, ademas de un modo de razonamiento configurable (low, medium, high) y acceso completo a la cadena de pensamiento.

La relevancia del modelo radica en su licencia Apache 2.0 permisiva, que permite uso comercial sin restricciones de copyleft, y en su capacidad de ejecutarse en hardware de un solo nodo, lo que lo posiciona como una alternativa abierta a modelos propietarios de gran tamano para despliegues en produccion. El repositorio aqui referenciado (Drag0n66/gpt-oss-120b) es una copia no oficial del modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture-of-Experts (MoE) |
| Parametros totales | 116.829.156.672 (aprox. 117B) |
| Parametros activos | 5.100 millones (5,1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (cuantizacion de pesos MoE aplicada en post-entrenamiento); tags indican 8-bit y mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gpt-oss-120b emplea una arquitectura transformer con capas Mixture-of-Experts, con 117.000 millones de parametros totales de los cuales solo 5.100 millones se activan por token. Los pesos del MoE fueron cuantizados en MXFP4 durante el post-entrenamiento, lo que reduce el footprint de memoria lo suficiente para que el modelo quepa en una unica GPU de 80 GB. Todos los benchmarks publicados por OpenAI se realizaron con esta misma cuantizacion MXFP4.

El modelo fue entrenado con el formato de respuesta harmony, un formato estructurado de conversacion que gestiona roles, canales y etiquetas think. Segun la model card, el modelo no funciona correctamente si no se usa este formato. Se desconoce el numero exacto de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO, ya que estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento avanzado con modo de esfuerzo configurable (low, medium, high).
- Cadena de pensamiento completa y accesible para depuracion (no destinada a mostrarse al usuario final).
- Capacidades agenticas nativas: function calling, navegacion web y ejecucion de codigo Python.
- Salidas estructuradas (structured outputs).
- Soporte de tool calling / function calling integrado.
- Razonamiento multi-paso para tareas complejas.
- Fine-tuning completo mediante ajuste de parametros.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento en produccion: el modelo puede ejecutar tareas de razonamiento de alta complejidad con esfuerzo configurable, ajustando la latencia segun la necesidad del pipeline.
- Agentes autonomos: gracias al function calling nativo y la ejecucion de codigo Python, puede construir agentes que consulten APIs, ejecuten scripts y encadenen pasos multi-paso.
- Generacion de codigo asistida: integrable en pipelines de CI/CD para revision de codigo, generacion de tests y refactorizacion, con soporte de salidas estructuradas para validacion automatica.
- Navegacion web automatizada: el soporte nativo de browsing permite construir asistentes de investigacion que consulten y sinteticen informacion de la web.
- Atencion al cliente con contexto largo: adecuado para conversaciones multi-turno complejas, aunque la longitud de contexto no esta disponible en la informacion proporcionada.
- Despliegue en un solo nodo: al caber en una GPU H100 o MI300X de 80 GB, es viable para entornos de produccion con requisitos de privacidad que impiden usar APIs externas.
- Fine-tuning especializado: la licencia Apache 2.0 y el soporte de ajuste de parametros permiten adaptar el modelo a dominios concretos (legal, sanitario, financiero) sin restricciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 80 GB en cuantizacion MXFP4 (el modelo esta disenado para caber en una GPU de 80 GB).
- GPU recomendadas: NVIDIA H100 (80 GB) o AMD MI300X (80 GB) para produccion.
- GPU de consumo: el modelo de 120B no cabe en GPUs consumer tipicas (RTX 4090 con 24 GB); la variante gpt-oss-20b esta pensada para ejecutarse en 16 GB de memoria.
- Opciones de despliegue: vLLM (version 0.10.1+gptoss con wheels especificos), Transformers, Transformers Serve, Ollama (gpt-oss:120b), LM Studio, PyTorch/Triton con implementaciones de referencia.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-120b | 117B | 5,1B | no disponible | Apache 2.0 | Pesos abiertos |
| gpt-oss-20b | 21B | 3,6B | no disponible | Apache 2.0 | Pesos abiertos |
| Modelos comparables de 100B+ | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion proporcionada es con gpt-oss-20b, la variante menor de la misma familia, orientada a baja latencia y uso local o especializado. No se dispone de datos de benchmarks para comparar el rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- El modelo solo funciona correctamente con el formato de respuesta harmony; usarlo con otro formato produce resultados incorrectos.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales.
- Se desconocen los sesgos conocidos del modelo; no hay informacion al respecto.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft ni riesgo de patentes, segun la model card.
- El repositorio Drag0n66/gpt-oss-120b es una copia no oficial con 0 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial openai/gpt-oss-120b.
- La fecha de creacion del repositorio (2026-12-13) y el tamano del repo (195,8 GB) deben verificarse antes de su uso.

## Enlaces

- Repositorio Hugging Face (copia no oficial): https://huggingface.co/Drag0n66/gpt-oss-120b
- Repositorio oficial: https://huggingface.co/openai/gpt-oss-120b
- Variante menor: https://huggingface.co/openai/gpt-oss-20b
- Coleccion gpt-oss: https://huggingface.co/collections/openai/gpt-oss-68911959590a1634ba11c7a4
- Sitio web: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Paper / model card: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Lista de recursos: https://github.com/openai/gpt-oss/blob/main/awesome-gpt-oss.md
