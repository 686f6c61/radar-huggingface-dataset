# kjarni-ai/distilgpt2

## Resumen

DistilGPT2 es la versión destilada de GPT-2 publicada originalmente por Hugging Face. El repositorio `kjarni-ai/distilgpt2` no introduce ningún cambio en los pesos: se trata de un reempaquetado byte a byte de los safetensors, la configuración y el tokenizador de `distilbert/distilgpt2` en la revisión `2290a62682d06624634c1f46a6ad5be0f47f38aa`, pensado para ejecutarse con Kjarni, un runtime nativo en Rust que evita depender de Python, PyTorch o un servidor.

El modelo resuelve generación de texto en inglés por continuación libre: recibe un prefijo y lo continúa. No está ajustado por instrucciones, por lo que no mantiene conversaciones ni sigue comandos de forma fiable. Con 82 millones de parámetros (88.204.032 según los safetensors) y una ventana de contexto de 1.024 tokens, es un modelo pequeño, rápido y de baja huella de memoria, adecuado para entornos locales y sin conexión.

Su relevancia actual es acotada pero concreta: sirve como referencia de bajo coste para prototipos de generación de texto, pruebas de pipelines de inferencia en Rust o C#, y como ejemplo de despliegue sin dependencias pesadas. Para aplicaciones reales de asistente o de instrucciones, el propio autor recomienda modelos ajustados como Llama-3.2-1B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de GPT-2 (destilado) |
| Parametros totales | 88.204.032 (82 M según la model card) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors en precisión original) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilGPT2 es un transformer decoder-only obtenido por destilación de GPT-2. Según la model card, se entrenó sobre OpenWebText para imitar al GPT-2 más pequeño, reduciendo el número de parámetros de 124 millones a 82 millones y manteniendo la misma arquitectura de atención causal. La destilación busca reproducir la distribución de salida del profesor con menos cómputo, a costa de una fluidez algo inferior.

El repositorio de kjarni-ai no aporta información adicional sobre el entrenamiento: no se detalla el número exacto de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card remite a la ficha original de Hugging Face para esos datos. La innovación de esta publicación es de empaquetado, no de modelado: se eliminan las copias de pesos en PyTorch, TensorFlow, Flax, ONNX, Core ML, TFLite y rust-bert, dejando únicamente safetensors para el runtime Kjarni.

## Capacidades

- Generación de texto en inglés por continuación de un prefijo, con decodificación greedy o por muestreo (temperatura, top-k, top-p).
- Control de repetición mediante penalización de repetición (por defecto 1.1 en la CLI de Kjarni); sin ella el modelo tiende a repetirse.
- Ejecución local sin Python, PyTorch ni servidor, desde un binario nativo o desde la librería Rust.
- API Rust asíncrona (`kjarni::generator::Generator`) y CLI (`kjarni generate`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- No es multilingüe: solo inglés.
- No está ajustado por instrucciones; los paquetes de C#, Python, Go y C++ ofrecen `Chat` para modelos instruct, no para este.

## Casos de uso

- Prototipado rápido de generación de texto: permite validar un pipeline de inferencia en Rust con un modelo de 350 MB que se descarga en el primer uso, sin instalar PyTorch ni CUDA.
- Pruebas de integración y CI: al ser determinista con decodificación greedy, los tests pueden comparar la salida exacta esperada, como ilustra la propia model card.
- Autocompletado de texto en herramientas de escritura locales: continúa frases en inglés con baja latencia y sin conexión, útil en entornos aislados o con requisitos de privacidad.
- Generación de texto de relleno o sintético para pruebas de UI y maquetación: produce párrafos en inglés de forma barata y reproducible.
- Evaluación comparativa de runtimes: sirve como baseline ligero para medir throughput y latencia de Kjarni frente a otras implementaciones.
- Docencia y experimentación: permite estudiar destilación y decodificación autoregresiva con un modelo de 82 M de parámetros que cabe en cualquier máquina.
- Generación de ideas o borradores cortos en inglés: con muestreo (temperatura, top-k, top-p) puede producir variaciones de una misma frase de arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 350 MB en precisión original (el modelo pesa aproximadamente 350 MB y el repo ocupa 0.4 GB); con cuantización a 8 bits o 4 bits bajaría a cifras del orden de 90-180 MB, aunque el repo no incluye pesos cuantizados.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) lo ejecuta sobradamente. También funciona en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de equipos sin GPU dedicada.
- Opciones de despliegue: runtime Kjarni (binario nativo o librería Rust); la model card no menciona soporte oficial para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kjarni-ai/distilgpt2 | 82 M (88,2 M en safetensors) | 1.024 | Apache 2.0 | Reempaquetado para Kjarni; solo inglés; sin ajuste por instrucciones |
| distilbert/distilgpt2 (original) | 82 M | 1.024 | Apache 2.0 | Incluye pesos en múltiples formatos (PyTorch, TF, ONNX, etc.); misma calidad |
| gpt2 | 124 M | 1.024 | MIT (según la ficha original) | Modelo profesor; algo más fluido y más pesado; sin ajuste por instrucciones |

## Limitaciones y advertencias

- No está ajustado por instrucciones: continúa el texto que recibe y no sigue comandos ni mantiene conversaciones coherentes.
- Riesgo alto de repetición: sin penalización de repetición tiende a repetirse, como advierte la model card.
- Riesgo de alucinación y de generar contenido factualmente incorrecto, heredado de GPT-2.
- Solo inglés; no cubre otros idiomas.
- Ventana de contexto limitada a 1.024 tokens.
- Fluidez inferior a la de GPT-2 por el proceso de destilación.
- Sesgos heredados del corpus OpenWebText y del modelo original; la ficha remite a la model card original para su detalle.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías y no está afiliado a Hugging Face.
- El repositorio no incluye pesos cuantizados ni formatos alternativos, lo que limita su uso fuera del runtime Kjarni.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/distilgpt2
- Modelo base original: https://huggingface.co/distilbert/distilgpt2
- GPT-2 (modelo profesor): https://huggingface.co/kjarni-ai/gpt2
- Llama-3.2-1B-Instruct en Kjarni: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Documentación de Kjarni: https://kjarni.ai
