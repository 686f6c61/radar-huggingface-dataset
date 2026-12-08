# mradermacher/Tane-Heretic-Gemma-4-E2B-GGUF

## Resumen

Tane-Heretic-Gemma-4-E2B-GGUF es una cuantizacion estatica en formato GGUF del modelo Tane-Heretic-Gemma-4-E2B, publicado por el usuario mradermacher en Hugging Face. El modelo base pertenece al proyecto Project-Ikusei y, por su nomenclatura, deriva de la familia Gemma 4 en su variante E2B (presumiblemente una version eficiente de aproximadamente 2.000 millones de parametros activos). El repositorio contiene unicamente los pesos cuantizados, no el modelo original ni su model card completa.

La relevancia de esta publicacion es limitada y practica: ofrece los pesos en multiples niveles de cuantizacion (desde Q2_K hasta Q8_0 e IQ4_XS) para facilitar su ejecucion en hardware de consumo mediante llama.cpp u Ollama. Sin embargo, al tratarse de un derivado de un modelo del que no se dispone de documentacion tecnica en la informacion proporcionada, muchos de sus atributos (licencia, idiomas, contexto, datos de entrenamiento) no pueden confirmarse.

El dato objetivo disponible es el recuento de parametros en safetensors: 4.628.569.635 parametros totales, lo que sugiere que el modelo base es mayor de lo que la etiqueta "E2B" podria indicar, o bien que incluye componentes adicionales (por ejemplo, un encoder multimodal o modulos de proyeccion). El tamano del repositorio es de 47,9 GB, coherente con un conjunto de cuantizaciones que incluye F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Gemma 4, variante E2B) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La nomenclatura "Gemma-4-E2B" sugiere una variante de la familia Gemma 4 de Google, posiblemente con un diseno eficiente (E) de aproximadamente 2.000 millones de parametros activos, aunque el recuento real de safetensors (4.628 millones) indica que el modelo completo es mayor. No se puede confirmar si emplea un transformer denso, una arquitectura MoE o un esquema hibrido.

Tampoco hay datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El termino "Heretic" en el nombre podria referirse a un ajuste fino con fines de eliminacion de rechazos o modificacion de comportamiento, pero esto es una inferencia no verificada y no debe tomarse como dato. El repositorio solo documenta el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la omision del componente mmproj, lo que sugiere que el modelo base podria incluir capacidades multimodales no preservadas en estas cuantizaciones.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio indica que el modelo esta orientado a dialogos multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que puede servirse mediante infraestructura de inferencia estandar.
- Capacidades multimodales: no confirmadas en estas cuantizaciones, ya que el proceso de conversion indica skip_mmproj, es decir, el proyector multimodal fue omitido.
- Tool calling y function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar el modelo en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, util para prototipos sin conexion.
- Experimentacion con cuantizacion: el repositorio ofrece doce variantes de cuantizacion, lo que permite comparar la degradacion de calidad entre Q2_K y Q8_0 en una misma tarea.
- Chat conversacional offline: la orientacion conversacional del modelo base lo hace adecuado para asistentes locales en entornos sin acceso a la nube.
- Evaluacion de derivados comunitarios: util para investigadores que quieran estudiar el efecto de ajustes finos comunitarios (tipo "Heretic") sobre un modelo base conocido.
- Integracion en pipelines con llama.cpp: al ser GGUF, puede incorporarse en aplicaciones de escritorio o moviles mediante bindings de llama.cpp.
- Base para pruebas de inferencia en CPU: las cuantizaciones de menor tamano (Q2_K, Q3_K_S) permiten ejecucion en CPU con RAM moderada, aunque con perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.628 millones de parametros, una cuantizacion Q4_K_M ocuparia aproximadamente 2,8-3,2 GB; Q8_0 en torno a 5 GB; F16 cerca de 9,3 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores para cuantizaciones altas; A100 o H100 para F16 en produccion.
- Cabe en GPU de consumo: si, en la mayoria de GPUs con 8 GB o mas para cuantizaciones Q4 y Q5; Q8_0 requiere 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tane-Heretic-Gemma-4-E2B-GGUF | 4.628 millones | no disponible | no disponible | GGUF en HF |
| Gemma 2 2B (referencia de familia) | 2.600 millones | 8.192 tokens | Gemma Terms | safetensors y GGUF |
| Qwen2.5 3B | 3.100 millones | 32.768 tokens | Apache 2.0 | safetensors y GGUF |
| Llama 3.2 3B | 3.200 millones | 128.000 tokens | Llama 3.2 Community | safetensors y GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que no puede establecerse una comparacion cuantitativa con las alternativas.

## Limitaciones y advertencias

- Ausencia de model card completa: no se documentan sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Licencia no especificada: no puede confirmarse si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base (Project-Ikusei/Tane-Heretic-Gemma-4-E2B).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluaciones publicadas no puede acotarse.
- Perdida de capacidades multimodales: el proceso de cuantizacion omite el componente mmproj, por lo que estas versiones GGUF no conservan vision u otras modalidades del modelo base.
- Idiomas no confirmados: no hay informacion sobre cobertura linguistica.
- Contexto desconocido: no puede planificarse su uso en tareas de contexto largo sin verificar la ventana real del modelo base.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- El termino "Heretic" sugiere un ajuste fino orientado a reducir rechazos, lo que puede implicar menor alineacion de seguridad; debe evaluarse antes de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tane-Heretic-Gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/Project-Ikusei/Tane-Heretic-Gemma-4-E2B
