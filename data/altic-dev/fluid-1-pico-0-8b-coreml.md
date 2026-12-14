# altic-dev/Fluid-1-Pico-0.8B-CoreML

## Resumen

Fluid-1 Pico 0.8B CoreML es un artefacto de modelo publicado por altic-dev, un ajuste fino del modelo Qwen/Qwen3.5-0.8B convertido al formato CoreML para su ejecución nativa en el ecosistema Apple (macOS, iOS, iPadOS). Con 0,8 mil millones de parámetros, se posiciona en la gama ultraligera, pensada para inferencia en dispositivo con requisitos de memoria muy reducidos y sin dependencia de GPU dedicada.

El modelo resuelve el problema de desplegar un LLM de propósito general en hardware de consumo Apple, aprovechando las unidades Neural Engine y los aceleradores Metal del silicio de Apple. Al derivar de Qwen3.5-0.8B, hereda la arquitectura transformer densa del modelo base y su tokenizador multilingüe, aunque el autor no documenta en la model card el proceso exacto de conversión ni los datos de ajuste fino empleados.

La relevancia actual del artefacto es limitada pero específica: cubre el nicho de aplicaciones on-device para plataformas Apple donde no es viable cargar pesos en FP16 desde safetensors ni depender de un servidor. La licencia es un punto crítico, ya que combina los términos Apache 2.0 del modelo upstream con restricciones adicionales de ALTIC que exigen permiso escrito para uso comercial, reventa alojada o integración en terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-0.8B), empaquetado en CoreML |
| Parametros totales | 0,8 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el tamano del repo, 1,8 GB, sugiere pesos en precision reducida, probablemente FP16 o INT8, pero no se documenta) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3.5-0.8B, sin confirmar por el autor) |
| Licencia | altic-non-commercial-with-apache-2.0-upstream (Apache 2.0 upstream + terminos ALTIC restrictivos) |
| Formato de pesos | CoreML (paquete .mlpackage/.mlmodelc); el repo no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-0.8B, un transformer denso de la familia Qwen 3.5. La model card no detalla la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF, DPO o SFT. Tampoco se especifica si el ajuste fue supervisado sobre instrucciones, sobre datos de dominio concreto o si se trata únicamente de una conversión de formato sin modificación de pesos.

La innovación técnica principal es el empaquetado en CoreML, que permite ejecutar el modelo sobre Neural Engine y GPU integrada de Apple mediante el runtime Core ML. No se documentan técnicas de decodificación especulativa, atención lineal ni otras optimizaciones de inferencia más allá del propio formato CoreML. El repositorio pesa 1,8 GB, lo que es coherente con un modelo de 0,8B parámetros almacenado en precisión de 16 bits junto con los metadatos del paquete CoreML.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen3.5-0.8B.
- Razonamiento básico y respuesta a instrucciones, sujeto a la calidad del ajuste fino de ALTIC, no documentada.
- Capacidades multilingües presumiblemente heredadas del tokenizador Qwen, aunque el autor no declara idiomas soportados.
- Ejecución on-device en plataformas Apple mediante Core ML, sin necesidad de servidor.
- Soporte de tool calling y function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Modo thinking, visión o audio: no disponible en la documentación.

## Casos de uso

- Aplicaciones iOS y iPadOS con inferencia local: el modelo puede integrarse como módulo CoreML dentro de una app para generar texto sin conexión, aprovechando el Neural Engine y evitando costes de API y latencia de red.
- Asistentes de escritura offline en macOS: autocompletado, reescritura y resumen de notas en aplicaciones de productividad, con la ventaja de que los datos no salen del dispositivo.
- Clasificación y etiquetado de texto en el borde: procesamiento de correos, mensajes o tickets en local para categorización y enrutamiento, adecuado por el reducido consumo de memoria del modelo de 0,8B.
- Prototipado rápido de funcionalidades LLM en entornos Apple: validación de ideas de producto con un artefacto CoreML listo para usar antes de invertir en modelos mayores o en infraestructura cloud.
- Filtrado y moderación de contenido on-device: análisis de texto generado por el usuario en aplicaciones de chat o foros, con inferencia local que reduce la exposición de datos sensibles.
- Extracción de entidades y parsing de formularios: tareas de NLP estructurado en dispositivos Apple donde no se requiere un modelo grande y prima la privacidad y la latencia baja.
- Educación y demos técnicas: ejemplo de despliegue CoreML de un LLM para talleres y pruebas de concepto sobre el stack de Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; al ser CoreML, el modelo se ejecuta sobre memoria unificada del sistema Apple. Con 1,8 GB de repositorio, la huella en memoria debería situarse en el entorno de 1 a 2 GB, aunque el autor no lo confirma.
- GPU recomendadas: no aplica; el runtime objetivo es Core ML sobre Neural Engine y GPU integrada de chips Apple (serie M y A).
- Cabe en hardware de consumo: sí, previsiblemente en cualquier Mac con chip Apple Silicon y en iPhone/iPad recientes con Neural Engine, aunque no se documentan los requisitos mínimos exactos.
- Opciones de despliegue: Core ML (runtime nativo de Apple), coremltools para conversión y validación; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al no publicarse pesos en safetensors o GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fluid-1 Pico 0.8B CoreML | 0,8B | no disponible | CoreML | ALTIC no comercial + Apache 2.0 upstream | Hugging Face (altic-dev) |
| Qwen3.5-0.8B | 0,8B | no disponible | safetensors (presumible) | Apache 2.0 | Hugging Face (Qwen) |
| Modelos on-device Apple equivalentes | no disponible | no disponible | CoreML / MLX | variable | no disponible |

La comparación directa con otras alternativas on-device para Apple no está documentada en la información proporcionada. El principal contraste es con su propio modelo base: Qwen3.5-0.8B ofrece pesos estándar y licencia Apache 2.0 sin restricciones adicionales, mientras que Fluid-1 Pico añade el empaquetado CoreML pero impone términos de uso más restrictivos.

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial, la redistribución, la reventa alojada y la integración en terceros requieren permiso escrito previo de ALTIC, lo que limita seriamente su adopción en producción.
- Con 0,8B parámetros, la capacidad de razonamiento, la precisión factual y el rendimiento en tareas complejas son inherentemente limitados en comparación con modelos de mayor tamaño.
- Riesgo de alucinación elevado en un modelo de esta escala, especialmente en dominios especializados.
- No se documentan los datos de ajuste fino, por lo que se desconoce el sesgo introducido por ALTIC y la calidad real del ajuste.
- No se declaran idiomas soportados ni longitud de contexto; el uso multilingüe o con contextos largos no está garantizado.
- El formato CoreML ata el modelo al ecosistema Apple; no es portable a Linux, Windows o servidores con GPU NVIDIA sin reconversión.
- La ausencia de benchmarks y de documentación técnica detallada impide evaluar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica falta de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/altic-dev/Fluid-1-Pico-0.8B-CoreML
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0 del upstream: incluida en el repositorio como `LICENSE-QWEN-APACHE-2.0`
- Términos de ALTIC: incluidos en el repositorio como `ALTIC-MODEL-TERMS.md`
