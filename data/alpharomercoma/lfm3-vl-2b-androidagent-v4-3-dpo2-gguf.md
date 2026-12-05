# alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-dpo2-GGUF

## Resumen

LFM3-VL-2B-AndroidAgent-v4.3-dpo2-GGUF es la distribucion en formato GGUF del modelo experimental LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la operacion de interfaces graficas de Android a partir de capturas de pantalla. Lo publica el usuario alpharomercoma dentro del proyecto ExperimentalMachines, que mantiene codigo, constructores de datos y arneses de evaluacion en su repositorio de GitHub. El modelo resuelve la tarea de "mobile agent": dado un objetivo en ingles y una captura de pantalla del telefono, predice la siguiente accion sobre la UI (toque, deslizamiento, escritura de texto).

Arquitectonicamente es un modelo vision-lenguaje de aproximadamente 1.730 millones de parametros en safetensors (1.728.801.600 exactos), con una torre de vision congelada durante el ajuste fino y un proyector multimodal que se distribuye por separado en el GGUF. El repositorio pesa 1,3 GB e incluye el modelo de lenguaje cuantizado en Q4_K_M y el proyector de vision en Q8_0. La ventana de contexto configurada en las evaluaciones es de 8192 tokens, con un maximo de 1024 tokens por imagen.

Es relevante ahora porque demuestra un flujo completo de ajuste fino de un VLM pequeno para agentes de GUI moviles y porque el autor lo marca explicitamente como modelo de desarrollo, conservado solo para reproducibilidad. La model card recomienda no usarlo en produccion y dirigirse en su lugar a la version principal LFM3-VL-2B-MobileAgent. La licencia es LFM Open License v1.0, heredada de LiquidAI/LFM3-VL-2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (VLM) con torre de vision y proyector multimodal; fine-tune de LiquidAI/LFM3-VL-2B |
| Parametros totales | 1.728.801.600 (safetensors); el GGUF publicado es Q4_K_M del modelo de lenguaje |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio documentada; maximo de 1024 tokens por imagen |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje); Q8_0 (proyector de vision, mmproj) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp); convertido desde F16 con llama.cpp cd959bae9 |

## Arquitectura y entrenamiento

El modelo es un VLM de ~1,73 mil millones de parametros construido sobre LiquidAI/LFM3-VL-2B. La torre de vision no se modifico durante el ajuste fino: el proyector multimodal publicado (mmproj-LFM3-VL-2B-Q8_0.gguf) es identico al de LiquidAI/LFM3-VL-2B-GGUF. El ajuste fino se aplico sobre el modelo de lenguaje y se documento como entrenamiento a partir de demostraciones grabadas, sin interaccion con telefonos reales durante el entrenamiento. El nombre del modelo base (DPOStopMistakes) sugiere una etapa de optimizacion por preferencias directas (DPO) orientada a reducir errores, aunque la model card no detalla hiperparametros, numero de tokens de entrenamiento ni composicion del dataset.

El pipeline de conversion es reproducible: convert_hf_to_gguf.py de llama.cpp (commit cd959bae9) genera F16 y despues se aplica llama-quantize Q4_K_M. El autor afirma que el mismo procedimiento reproduce el GGUF de la version principal byte a byte. Para servir el modelo se usa llama-server con el modelo de lenguaje y el proyector de vision, contexto de 8192, --image-max-tokens 1024, --reasoning-format deepseek, un solo slot (-np 1) y todas las capas en GPU (-ngl 99). La referencia a --reasoning-format deepseek indica que el modelo emite etiquetas think en su formato de salida.

## Capacidades

- Generacion de acciones sobre UI movil de Android a partir de una captura de pantalla y un objetivo en ingles.
- Comprension de imagen-texto (pipeline image-text-to-text): interpreta la pantalla y produce la siguiente accion.
- Razonamiento de un solo paso: el modelo predice una accion por captura, sin planificacion multi-paso autonoma.
- Formato conversacional con soporte de etiquetas think en la salida (reasoning-format deepseek en llama.cpp).
- Memoria limitada: mantiene un historial de texto de hasta 8 pasos.
- Capacidades multilingues: solo ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Investigacion en agentes de GUI moviles: sirve como punto de partida reproducible para estudiar como un VLM pequeno mapea capturas de pantalla a acciones; el autor conserva el modelo precisamente para reproducir resultados.
- Reproduccion de benchmarks: al ser el artefacto GGUF exacto sobre el que se ejecutaron las evaluaciones del proyecto, permite replicar las metricas publicadas en el repositorio de ExperimentalMachines.
- Prototipado en local de asistentes de telefono: con Q4_K_M y el proyector Q8_0 cabe en equipos modestos y permite experimentar con automatizacion de tareas sencillas en un dispositivo de pruebas.
- Generacion de datos sinteticos de interaccion: usar las predicciones del modelo para anotar o aumentar datasets de trayectorias de UI antes de entrenar un agente mayor.
- Evaluacion comparativa de cuantizaciones: el par Q4_K_M + mmproj Q8_0 permite medir la perdida de precision frente al modelo en F16 en tareas de percepcion de pantalla.
- Docencia y demostraciones: un VLM de menos de 2 mil millones de parametros es adecuado para explicar pipelines de VLM y agentes de GUI en entornos con recursos limitados.
- No se recomienda su uso en produccion ni en telefonos con cuentas, mensajes o pagos reales; el autor lo desaconseja explicitamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de resultados del repositorio del proyecto (docs/results.md) para las metricas, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,3 GB; con Q4_K_M del modelo de lenguaje y Q8_0 del proyector, la huella en memoria es de aproximadamente 1,5-2 GB, mas la cache KV para 8192 tokens de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM deberia poder cargar el modelo; con -ngl 99 se descargan todas las capas a GPU.
- Cabe en GPU consumer: si, dado el tamano inferior a 2 mil millones de parametros cuantizados a 4 bits.
- Opciones de despliegue: llama.cpp (llama-server), con el modelo de lenguaje y el proyector mmproj; el autor documenta el comando exacto de servicio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de referencia: -c 8192, --image-max-tokens 1024, --reasoning-format deepseek, -np 1, -ngl 99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| LFM3-VL-2B-AndroidAgent-v4.3-dpo2-GGUF (este) | 1,73 B | 8192 (config. de servicio) | en | LFM Open License v1.0 | Modelo de desarrollo, no recomendado |
| LiquidAI/LFM3-VL-2B | no disponible | no disponible | no disponible | LFM Open License v1.0 | Modelo base original |
| LFM3-VL-2B-MobileAgent (version principal del proyecto) | no disponible | no disponible | en | LFM Open License v1.0 | Version recomendada por el autor |
| LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes | no disponible | no disponible | en | LFM Open License v1.0 | Modelo base de este GGUF |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducibilidad y recomienda no usarlo; la alternativa es LFM3-VL-2B-MobileAgent.
- Uso inseguro: no debe operar de forma desatendida en un telefono con cuentas, mensajes o pagos reales.
- Solo admite objetivos en ingles y una unica captura de pantalla por paso.
- Memoria limitada a un historial de texto de 8 pasos; no hay memoria de largo plazo.
- Entrenado solo con demostraciones grabadas, nunca con interaccion en un telefono real durante el entrenamiento, lo que puede generar un desajuste con el entorno real.
- Riesgo de alucinacion en la prediccion de acciones o en la interpretacion de elementos de la pantalla no vistos en el entrenamiento.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar.
- La torre de vision no se ajusto, por lo que la calidad de percepcion depende del modelo base LiquidAI/LFM3-VL-2B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alpharomercoma/LFM3-VL-2B-AndroidAgent-v4.3-dpo2-GGUF
- Modelo base del fine-tune: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-DPOStopMistakes
- Version principal recomendada: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI en GGUF: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
