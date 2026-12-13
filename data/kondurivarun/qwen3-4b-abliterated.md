# kondurivarun/Qwen3-4B-abliterated

## Resumen

Qwen3-4B-abliterated es una version modificada del modelo Qwen3-4B de Alibaba, publicada por el usuario kondurivarun en Hugging Face. Se trata de un proceso de "abliteration", una tecnica de interpretabilidad que consiste en identificar y eliminar (o proyectar fuera) las direcciones de activacion asociadas a la capa de rechazo del modelo, de modo que el modelo deja de negarse a responder ante ciertas peticiones. El resultado es un modelo de 4.022.468.096 parametros (aproximadamente 4 mil millones) con licencia Apache 2.0 y pesos en formato safetensors.

El modelo hereda la arquitectura transformer densa de Qwen3-4B, con una ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 mediante configuracion), y esta disenado principalmente para generacion de texto conversacional en ingles. El repositorio tiene acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. Fue creado el 13 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

La relevancia de esta ficha es doble: por un lado, documenta una variante de un modelo base ampliamente utilizado (Qwen3-4B) con fines de investigacion en seguridad e interpretabilidad; por otro, advierte de las implicaciones practicas de desplegar un modelo al que se le ha eliminado el comportamiento de rechazo, lo que aumenta el riesgo de contenido problematico y reduce las garantias de alineamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (extensible a 131.072 segun configuracion de Qwen3) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales en safetensors; compatible con cuantizacion estandar: GGUF, AWQ, GPTQ) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 8,1 GB |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3-4B original, que emplea una arquitectura transformer densa con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, tal como corresponde a la familia Qwen3. El proceso de abliteration no constituye un reentrenamiento: se aplica una intervencion sobre los pesos (tipicamente una proyeccion ortogonal que elimina la componente de las activaciones en la direccion del vector de rechazo) identificada mediante analisis de diferencias de activacion entre prompts aceptados y rechazados. No se dispone de informacion sobre el dataset de calibracion utilizado ni sobre el numero de tokens empleados en el proceso.

No hay datos publicados sobre la composicion del dataset de entrenamiento del modelo base en esta ficha, ni sobre si se aplico RLHF o DPO adicional tras la abliteration. La model card no documenta innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia intervencion de abliteration. El modelo conserva el modo "thinking" de Qwen3, que emplea etiquetas think para el razonamiento interno antes de la respuesta final, aunque no se especifica si la abliteration afecta a este comportamiento.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento de multiples pasos con modo thinking (etiquetas think), heredado de Qwen3.
- Generacion de codigo y resolucion de problemas matematicos basicos, segun las capacidades del modelo base.
- Soporte de tool calling / function calling (heredado de Qwen3, aunque no verificado tras la abliteration).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno dentro de la ventana de contexto.
- Comportamiento de rechazo reducido o eliminado: el modelo tiende a responder a peticiones que el modelo base rechazaria, lo que es el objetivo declarado de la abliteration.
- Capacidades multilingues limitadas al ingles segun la model card (el modelo base Qwen3 soporta mas idiomas, pero esta variante declara solo ingles).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en interpretabilidad y seguridad: el modelo sirve para estudiar como se representa el comportamiento de rechazo en los espacios de activacion y para evaluar la robustez de las tecnicas de alineamiento frente a intervenciones en los pesos.
- Evaluacion de tecnicas de red teaming: permite analizar la facilidad con la que un modelo alineado puede perder sus salvaguardas, lo que informa el diseno de defensas en produccion.
- Generacion de texto creativo sin restricciones: util para experimentacion con narrativa, guiones o contenido ficticio donde el modelo base podria ser excesivamente conservador, siempre en entornos controlados y con revision humana.
- Pruebas de regresion de pipelines de seguridad: desplegar el modelo en un entorno aislado para comprobar que los filtros de contenido de una aplicacion detectan salidas problematicas antes de exponer el sistema a usuarios.
- Benchmarking de degradacion de capacidades: comparar el rendimiento del modelo abliterado frente al Qwen3-4B original en tareas de razonamiento, codigo y matematicas para cuantificar el coste de la intervencion.
- Educacion y divulgacion: usar el modelo como ejemplo practico en cursos sobre alineamiento, sesgos y tecnicas de modificacion de modelos, con las advertencias eticas correspondientes.
- Prototipado de asistentes conversacionales en ingles: para entornos internos donde se acepta el riesgo y se requiere baja latencia en hardware consumer, dado el tamano de 4B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base. No se deben asumir los resultados del Qwen3-4B original como validos para esta variante sin una evaluacion propia, ya que la abliteration puede degradar el rendimiento en tareas que dependen del comportamiento de rechazo o del razonamiento alineado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB de pesos mas overhead, por lo que se recomiendan 10-12 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4_K_M): alrededor de 2,5-3 GB.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para consumer; A100, H100 o L40S para despliegue en servidor.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en cuantizacion de 4-8 bits; en FP16 requiere al menos 10-12 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM, llama.cpp, Ollama (previa conversion a GGUF), TGI (text-generation-inference, segun tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia orientativa para un modelo denso de 4B, se espera un throughput de decenas de tokens por segundo en una RTX 4090 en FP16, pero no se ha verificado para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-abliterated (este) | 4,02 B | 32.768 (ext. 131.072) | Apache 2.0 | Gated | Abliterado, solo ingles declarado |
| Qwen/Qwen3-4B | 4,02 B | 32.768 (ext. 131.072) | Apache 2.0 | Abierto | Modelo base con alineamiento completo |
| Llama 3.2 3B Instruct | 3,2 B | 131.072 | Llama 3.2 Community License | Gated | Multilingue, alineado |
| Gemma 2 2B Instruct | 2,6 B | 8.192 | Gemma Terms of Use | Abierto | Multilingue, alineado |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks publicados para esta variante. El modelo base Qwen3-4B es la referencia directa; las alternativas de Llama y Gemma se incluyen por tamano similar, pero sus condiciones de licencia y su comportamiento alineado difieren sustancialmente.

## Limitaciones y advertencias

- La abliteration elimina o reduce el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o eticamente problematico. No debe desplegarse en produccion sin filtros de contenido externos y supervision humana.
- Riesgo elevado de alucinacion, comun en modelos de 4B parametros y potencialmente agravado por la perdida de comportamiento de rechazo ante preguntas sin respuesta clara.
- Sesgos conocidos del modelo base Qwen3-4B, que no han sido corregidos ni auditados en esta variante.
- Idiomas soportados limitados al ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el acceso esta restringido (gated) y el despliegue comercial de un modelo abliterado puede conllevar responsabilidad legal por el contenido generado.
- No hay benchmarks publicados que cuantifiquen la degradacion de capacidades tras la abliteration; se recomienda evaluacion propia antes de cualquier uso.
- El repositorio no registra descargas ni likes, lo que sugiere ausencia de validacion comunitaria; tratar los pesos con cautela y verificar su integridad.
- El modelo conserva el modo thinking de Qwen3, que puede aumentar la latencia y el consumo de tokens en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kondurivarun/Qwen3-4B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio oficial de Qwen3 (GitHub): https://github.com/QwenLM/Qwen3
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Paper de Qwen3 (arXiv): https://arxiv.org/abs/2505.09388
