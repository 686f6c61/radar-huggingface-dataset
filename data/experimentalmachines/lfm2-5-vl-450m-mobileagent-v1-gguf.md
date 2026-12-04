# experimentalmachines/LFM2.5-VL-450M-MobileAgent-v1-GGUF

## Resumen

LFM2.5-VL-450M-MobileAgent-v1-GGUF es una compilación en formato GGUF del modelo experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly, un ajuste fino de LiquidAI/LFM2.5-VL-450M orientado a actuar como agente de interfaz gráfica (GUI agent) sobre Android. El modelo recibe una captura de pantalla y un objetivo en inglés, y produce la siguiente acción a ejecutar sobre el dispositivo. Está desarrollado por ExperimentalMachines y derivado de la familia LFM2.5 de Liquid AI, con 354.483.968 parámetros reales (etiquetado comercialmente como 450M).

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso muy concreto: control de móviles mediante visión-lenguaje con un modelo de menos de 400M de parámetros, pensado para ejecutarse en llama.cpp con cuantización de 4 bits. Por otro, el propio autor lo marca explícitamente como modelo de desarrollo, conservado únicamente para reproducir resultados y no recomendado para uso real; la alternativa sugerida es LFM3-VL-2B-MobileAgent.

La ventana de contexto operativa es de 8192 tokens según el comando de servicio documentado, y el modelo solo admite objetivos en inglés, una captura por paso y un historial de texto de 8 pasos sin memoria adicional. La licencia es LFM Open License v1.0, heredada del modelo base de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (hereda la de LiquidAI/LFM2.5-VL-450M); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuracion de servicio documentada con `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M para el modelo de lenguaje; Q8_0 para el proyector de visión (mmproj) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp, build `cd959bae9`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base LFM2.5-VL-450M de Liquid AI, que combina un codificador visual con un modelo de lenguaje para tareas image-text-to-text. El ajuste se ha realizado exclusivamente sobre el subconjunto AndroidControl, de ahí el sufijo "AndroidControlOnly" del modelo base. El proyector de visión (mmproj) no fue modificado por el fine-tune y se distribuye en Q8_0 como fichero separado.

El entrenamiento se basó únicamente en demostraciones grabadas; según la model card, el modelo nunca interactuó con un teléfono real durante el entrenamiento. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La compilación GGUF se generó con llama.cpp en el commit `cd959bae9`.

## Capacidades

- Comprensión de capturas de pantalla de Android y generación de la siguiente acción a ejecutar (image-text-to-text).
- Control de interfaz gráfica de un solo paso: una captura por paso, sin memoria más allá de un historial de texto de 8 pasos.
- Seguimiento de objetivos formulados en inglés.
- Formato conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso autónomo, matemáticas, generación de código ni audio en la información disponible.

## Casos de uso

- Reproducción de experimentos académicos: sirve para replicar las evaluaciones publicadas por ExperimentalMachines sobre AndroidControl, ya que son los ficheros exactos sobre los que se ejecutaron las pruebas.
- Investigación en agentes GUI de bajo coste: permite estudiar el comportamiento de un modelo de menos de 400M de parámetros en tareas de control de pantalla sin necesidad de infraestructura grande.
- Prototipado en llama.cpp: con `llama-server` y el mmproj se puede montar un servidor local de inferencia multimodal para experimentar con pipelines de captura de pantalla y acción.
- Benchmarking de cuantización: al estar disponible en Q4_K_M con proyector Q8_0, es útil para medir la degradación de un agente visual al cuantizar a 4 bits.
- Docencia y divulgación: ejemplo compacto de fine-tune multimodal orientado a una tarea concreta, útil para explicar el flujo captura-objetivo-acción.
- Comparación de arquitecturas: sirve como referencia de modelo pequeño frente a alternativas mayores como LFM3-VL-2B-MobileAgent en estudios de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 0,3 GB; con Q4_K_M para el modelo de lenguaje y Q8_0 para el proyector, la inferencia cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, con amplio margen, incluidas tarjetas de gama baja.
- Opciones de despliegue: llama.cpp mediante `llama-server -m LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-Q4_K_M.gguf --mmproj mmproj-LFM2.5-VL-450m-Q8_0.gguf -c 8192`. No se documentan otras opciones (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-MobileAgent-v1-GGUF (este) | 354.483.968 | 8192 | en | LFM Open License v1.0 | Modelo de desarrollo, no recomendado |
| experimentalmachines/LFM3-VL-2B-MobileAgent | no disponible | no disponible | no disponible | no disponible | Alternativa recomendada por el autor |
| LiquidAI/LFM2.5-VL-450M | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base original |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor indica explícitamente que se conserva solo para reproducir resultados y que no se recomienda su uso; sugiere LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de seguridad: no debe dejarse actuar de forma desatendida en un teléfono con cuentas, mensajes o pagos reales.
- Solo admite objetivos en inglés.
- Una única captura por paso y sin memoria más allá del historial de texto de 8 pasos.
- Entrenado solo con demostraciones grabadas, nunca con interacción real en un dispositivo.
- Riesgo de alucinación y de acciones incorrectas sobre la interfaz: no se documentan métricas de fiabilidad en la información disponible.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Idiomas: únicamente inglés; no hay soporte documentado de castellano.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-v1-GGUF
- Modelo base del fine-tune: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Alternativa recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
