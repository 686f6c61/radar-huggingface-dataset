# magenta-community/magenta-realtime-3

## Resumen

Magenta RealTime 3 es un modelo de audio a audio orientado a la interpretación musical en tiempo real, desarrollado originalmente por Google dentro del proyecto Magenta y portado a PyTorch por la comunidad magenta-community. Su función es escuchar audio musical en directo y generar automáticamente pistas de acompañamiento (bajo, batería u otros instrumentos) sincronizadas con la señal de entrada, con un presupuesto de latencia de 40 ms por frame.

El modelo es un Depthformer encoder-decoder de 2.300 millones de parámetros que trabaja sobre representaciones discretas de audio generadas por SpectroStream, un códec neural con cuantizador RVQ. El port a PyTorch reproduce token a token la referencia original en JAX en configuración greedy, tanto en modo simple como en modo batch-2 con guiado por logits (Mirror), lo que permite integrarlo en ecosistemas de inferencia PyTorch convencionales.

La relevancia actual del modelo reside en su orientación a aplicaciones interactivas: procesa frames de 40 ms (1.920 muestras a 48 kHz estéreo) y devuelve un frame de acompañamiento por cada frame de entrada, con un tiempo de cómputo de aproximadamente 31 ms en bf16 sobre una slice ZeroGPU `large`. Está publicado bajo licencia CC-BY 4.0 para los pesos y Apache 2.0 para el código del port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depthformer encoder-decoder (transformer) con codec neural SpectroStream (encoder, cuantizador RVQ y decoder) |
| Parametros totales | 2.300 millones (2,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frames de 40 ms, 1.920 muestras a 48 kHz estereo) |
| Tipos de cuantizacion | bf16 (Depthformer), fp32 (SpectroStream); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC-BY 4.0 (pesos), Apache 2.0 (codigo del port) |
| Formato de pesos | safetensors (`mrt3_base.safetensors` en bf16, `spectrostream.safetensors` en fp32), PyTorch state dict |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Depthformer encoder-decoder. La entrada de audio se codifica mediante SpectroStream, un codec neural que incluye encoder, cuantizador residual vectorial (RVQ) y decoder, y que transforma el audio en tokens discretos. El Depthformer opera sobre esos tokens y genera los tokens del acompañamiento, que SpectroStream decodifica de nuevo a audio. El condicionamiento de estilo se realiza mediante tokens MusicCoCa RVQ, donde cada nivel puede enmascararse con el valor `-1`, y el rol instrumental se selecciona mediante un índice (`role`) que abarca bajo, batería, otros, combinaciones de dos y todos.

El port a PyTorch incluye el modelo, un motor de streaming (`A2AEngine`) y herramientas de conversión desde los pesos originales de Google. En configuración greedy, el port reproduce token a token la referencia JAX, tanto en modo simple como en modo batch-2 con guiado por logits (Mirror). No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de acompañamiento musical en tiempo real (bajo, batería, otros o combinaciones) a partir de audio de entrada.
- Procesamiento por frames de 40 ms (1.920 muestras, 48 kHz, estéreo) con salida de un frame de acompañamiento por frame de entrada.
- Condicionamiento de estilo mediante tokens MusicCoCa RVQ, con enmascaramiento por nivel.
- Selección de rol instrumental mediante índice: bajo, batería, otros, bajo+batería, bajo+otros, batería+otros y todos.
- Modo batch-2 con guiado por logits (Mirror) para control adicional de la generación.
- Reproducibilidad determinista en configuración greedy respecto a la implementación de referencia en JAX.
- No se documentan capacidades de texto, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Acompañamiento musical en directo: el modelo escucha la interpretación de un músico y genera en tiempo real una pista de bajo o batería sincronizada, gracias al procesamiento por frames de 40 ms con latencia de cómputo de ~31 ms.
- Práctica instrumental individual: un intérprete puede practicar con un acompañamiento generado al vuelo sin necesidad de pistas pregrabadas, seleccionando el rol instrumental deseado.
- Jam sessions remotas: integrado en una aplicación de streaming de audio, el modelo puede generar acompañamiento para sesiones colaborativas en red donde la latencia es crítica.
- Herramientas de producción musical: generación de bocetos de arreglos (batería, bajo u otros) que el productor puede revisar y refinar posteriormente.
- Aplicaciones educativas de música: acompañamiento adaptativo para estudiantes que practican escalas, acordes o piezas, ajustando el rol instrumental según el ejercicio.
- Demos interactivas en navegador: el modelo puede desplegarse en Spaces de Hugging Face con ZeroGPU, como demuestra la demo Hello A2A, para experimentación pública sin infraestructura propia.
- Investigación en generación musical: el port a PyTorch facilita la experimentación con el modelo dentro de ecosistemas PyTorch, incluyendo variantes de guiado por logits y modos batch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento documentados son de latencia: aproximadamente 31 ms por frame en bf16 sobre una slice ZeroGPU `large`, dentro del presupuesto de 40 ms por frame para operación en tiempo real.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,9 GB; con pesos en bf16 (Depthformer) y fp32 (SpectroStream) se requiere al menos ese orden de magnitud de memoria, aunque no se documenta una cifra exacta de VRAM en uso.
- GPU recomendadas: no se especifican modelos concretos; la referencia documentada es una slice ZeroGPU `large` de Hugging Face.
- Cabe en GPU de consumo: no confirmado en la documentación; el tamaño de pesos (~4,9 GB) es compatible con GPUs de consumo de gama alta con suficiente VRAM, pero no se aporta confirmación oficial.
- Opciones de despliegue: inferencia directa con PyTorch mediante `mrt3_torch.engine` (`A2AEngine`, `load_models`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de audio).
- Latencia y throughput: ~31 ms por frame de 40 ms en bf16 sobre ZeroGPU `large`; throughput no documentado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base original es `google/magenta-realtime-3`, del que este port es una conversión a PyTorch, por lo que la comparación natural es con la implementación JAX de referencia, con la que el port es equivalente token a token en configuración greedy.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| magenta-community/magenta-realtime-3 | 2,3B | no disponible (frames de 40 ms) | CC-BY 4.0 (pesos), Apache 2.0 (codigo) | safetensors (PyTorch) | Port a PyTorch del modelo de Google |
| google/magenta-realtime-3 | 2,3B | no disponible (frames de 40 ms) | CC-BY 4.0 | no disponible (JAX) | Implementación de referencia original |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en audio a audio musical; no es un modelo de texto, visión ni propósito general.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de audio musical puede reflejar los sesgos de estilo y género musical presentes en sus datos de entrenamiento (no detallados).
- Riesgo de alucinación en el sentido de generar acompañamientos incoherentes o no sincronizados si la entrada difiere de la distribución de entrenamiento; no se documentan métricas de robustez.
- No se especifican limitaciones de idioma porque el modelo no procesa lenguaje.
- La licencia CC-BY 4.0 permite uso comercial con atribución; el código del port es Apache 2.0. Es necesario cumplir ambas licencias según el componente utilizado.
- El rendimiento en tiempo real depende del hardware: la latencia de ~31 ms por frame se midió en una slice ZeroGPU `large`; en hardware inferior podría superarse el presupuesto de 40 ms.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopción muy temprana y poca validación comunitaria.
- No se documentan cuantizaciones alternativas ni soporte para otros formatos de despliegue fuera de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/magenta-community/magenta-realtime-3
- Modelo base original: https://huggingface.co/google/magenta-realtime-3
- Demo en vivo (Hello A2A on ZeroGPU): https://huggingface.co/spaces/magenta-community/magenta-rt3
- Código del port: https://github.com/multimodalart/magenta-realtime-torch
