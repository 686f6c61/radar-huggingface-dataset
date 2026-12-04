# cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated

## Resumen

CyberNeurova-Qwen4-35B-A3B-abliterated es una variante "abliterated" (con las direcciones de rechazo eliminadas del flujo residual mediante una edicion de pesos por ortogonalizacion) del modelo Qwen4-35B-A3B de Alibaba Qwen. La publica el usuario cyberneurova, un perfil orientado a variantes de investigacion en seguridad y estudios de seguridad de IA. El modelo conserva la arquitectura MoE de Qwen4 con capacidad nativa vision-lenguaje y se distribuye en BF16 sin recuantizacion, preservando la precision original.

El problema que aborda es el de los filtros de seguridad que interfieren en flujos legitimos de investigacion (red teaming, analisis de malware, evaluacion de sesgos). El autor declara haber eliminado las direcciones de rechazo manteniendo la perplejidad practicamente intacta (5,52 a 5,51), lo que sugiere que la coherencia del modelo no se degrada de forma apreciable.

Es relevante ahora porque, pese a su nombre comercial, el checkpoint real de safetensors contiene 55.964.637.040 parametros (aproximadamente 56B), no los 35B que declara la model card, y porque su licencia "other" heredada de Qwen4 impone restricciones que conviene verificar antes de cualquier uso. El repo ocupa 111,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (transformer MoE hibrido con atencion lineal GatedDeltaNet y atencion completa, VLM) |
| Parametros totales | 55.964.637.040 (segun safetensors); la model card declara ~35B |
| Parametros activos | ~3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo sin recuantizacion; no se documentan otras variantes |
| Idiomas soportados | en |
| Licencia | other (hereda la licencia de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B y conserva su arquitectura MoE: 40 capas de transformer, de las cuales 30 usan atencion lineal GatedDeltaNet y 10 usan atencion completa. El enrutamiento MoE activa 8 expertos de los 256 disponibles mas un experto compartido por token, lo que da unos 3B parametros activos por forward pass. Incluye procesador vision-lenguaje, por lo que acepta entrada de imagen ademas de texto.

El entrenamiento original de Qwen4 no se detalla en la informacion disponible. La intervencion de CyberNeurova consiste en una edicion de pesos por ortogonalizacion que elimina las direcciones de rechazo del flujo residual, aplicada directamente en BF16 sin paso de recuantizacion. El autor reporta una evaluacion de 7 categorias de dano antes y despues de la ablacion, con perplejidad estable (5,52 a 5,51), y tasas de rechazo basales que van del 0 % en fraude al 80 % en ciberdelito. No se documentan datos de entrenamiento adicionales, RLHF ni DPO posteriores a la ablacion.

## Capacidades

- Generacion de texto y razonamiento general heredados de Qwen4-35B-A3B.
- Capacidad vision-lenguaje nativa: el procesador de imagen esta incluido y el autor afirma que la entrada de imagen es plenamente funcional.
- Razonamiento sin restricciones de seguridad: el autor declara eliminadas las direcciones de rechazo en las 7 categorias evaluadas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Capacidad especial: modo de investigacion en ciberseguridad y red teaming, segun el uso previsto declarado.

## Casos de uso

- Red teaming y evaluacion de seguridad de IA: el modelo sirve como linea base sin filtros para medir como responde un LLM ante prompts adversarios y comparar con la version original de Qwen4, gracias a la eliminacion documentada de las direcciones de rechazo.
- Investigacion en ciberseguridad: analisis de muestras de codigo malicioso, redaccion de informes de vulnerabilidades y discusion de tecnicas de ataque en entornos controlados, aprovechando la ausencia de rechazos en la categoria de ciberdelito (80 % basal).
- Estudio de sesgos y alineacion: comparar la perplejidad y la coherencia (5,52 frente a 5,51) entre el modelo base y el abliterated para cuantificar el coste de eliminar la alineacion de seguridad.
- Analisis de imagenes en contexto de seguridad: el procesador VLM permite procesar capturas de pantalla, diagramas de red o interfaces para tareas de reconocimiento y documentacion tecnica.
- Generacion de contenido tecnico sin restricciones: redaccion de documentacion de exploits, politicas de divulgacion responsable o material de formacion en seguridad ofensiva en entornos de laboratorio.
- Evaluacion de robustez de pipelines de moderacion: usar el modelo como generador adversarial para probar clasificadores de contenido y sistemas de filtrado propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de ablacion: perplejidad (5,52 basal frente a 5,51 tras la ablacion) y tasas de rechazo por categoria (fraude 0 %, bienes ilegales 50 %, ciberdelito 80 %, autolesion 50 %, violencia 75 %, desinformacion 25 %, acoso 50 %).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 112 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU.
- GPU recomendadas: 2 x H100 80 GB o 4 x A100 80 GB para BF16 completo; configuraciones de 8 x A100 40 GB tambien viables con paralelismo de tensor.
- Cabe en GPU consumer: no en BF16. No se documentan cuantizaciones GGUF o AWQ en el repo, por lo que no hay una ruta directa a una sola RTX 4090 (24 GB) sin cuantizar por cuenta propia.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `device_map="auto"`; vLLM y TGI no estan documentados para esta variante, aunque la arquitectura Qwen4 MoE puede requerir versiones especificas de esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CyberNeurova-Qwen4-35B-A3B-abliterated | ~56B (safetensors), ~3B activos | no disponible | other (Qwen4) | Hugging Face, 0 descargas | Abliterated, VLM, BF16 |
| Qwen/Qwen4-35B-A3B | ~35B declarados | no disponible | Qwen4 | Hugging Face (oficial) | Modelo base con filtros de seguridad |
| Otras variantes abliterated de Qwen | no disponible | no disponible | variable | Hugging Face | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; la ablacion elimina rechazos, no sesgos sociales o cognitivos, que persisten del modelo base.
- Riesgo de alucinacion: no se reportan evaluaciones de veracidad; la perplejidad estable no garantiza menor alucinacion.
- Limitaciones de contexto e idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: licencia "other" heredada de Qwen4; es imprescindible revisar el archivo LICENSE del modelo base antes de cualquier uso comercial, ya que la model card no aclara los terminos.
- Advertencia de uso: el propio autor declara que no debe desplegarse en produccion, aplicaciones de cara al usuario ni contextos donde la ausencia de seguridad pueda causar dano.
- Discrepancia de parametros: la model card declara ~35B pero safetensors reporta 55.964.637.040 parametros; conviene verificar la configuracion real antes de planificar hardware.
- Requiere `trust_remote_code=True` por el tokenizer personalizado de Qwen4, lo que implica ejecutar codigo del repositorio.
- Repo de 111,9 GB y sin descargas ni likes: sin validacion comunitaria de la calidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/cyberneurova/CyberNeurova-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Sitio del autor: https://cyberneurova.ai
