# alfredplpl/meguru-cpu-1p54b-magpie

## Resumen

Meguru CPU 1.54B es un modelo de lenguaje de tipo Looped MoE (mezcla de expertos con bloques compartidos repetidos) desarrollado por el usuario alfredplpl, orientado especificamente a inferencia en CPU. Con 1.536.606.720 parametros totales, el modelo emplea una arquitectura poco habitual: un decodificador compuesto por dos bloques de entrada, cuatro bloques intermedios compartidos que se ejecutan dos veces, y dos bloques de salida, donde cada bloque selecciona 2 de 42 expertos por token.

El modelo se ha preentrenado con aproximadamente 10.000 millones de tokens (3.000 millones iniciales mas 7.000 millones de continuacion), con una proporcion de japones a ingles de 1:8, y posteriormente se ha ajustado con el dataset de conversacion japones Magpie de LLM-jp (131.195 conversaciones, 16.400 pasos de SFT). La ventana de contexto es de solo 512 tokens, lo que lo situa como un modelo de proposito experimental y ligero.

Su relevancia actual radica en su enfoque de eficiencia: disenado para ejecutarse en CPU con PyTorch y Safetensors sin necesidad de GPU, lo que lo hace accesible para entornos con recursos limitados. No obstante, se trata de un modelo experimental con cero descargas y cero likes en el momento de la ficha, y el propio autor advierte de problemas de calidad en las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped MoE (transformer con bloques intermedios compartidos y repetidos) |
| Parametros totales | 1.536.606.720 (aprox. 1,54B) |
| Parametros activos | 2 de 42 expertos por token y bloque (numero de parametros activos no disponible) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Looped MoE con un decodificador estructurado en tres tramos: dos bloques de entrada, cuatro bloques intermedios compartidos que se ejecutan dos veces cada uno, y dos bloques de salida. En cada bloque, un mecanismo de enrutamiento selecciona 2 de 42 expertos por token, lo que reduce el coste computacional por token respecto a un modelo denso del mismo tamano. El modelo se distribuye en formato BF16 en safetensors y esta pensado para ejecutarse con PyTorch y la libreria Tokenizers en CPU.

El preentrenamiento utilizo aproximadamente 10.000 millones de tokens en total (unos 3.000 millones en la fase inicial y 7.000 millones adicionales en continuacion), con proporcion japones:ingles de 1:8 y aproximadamente un 10% de FineWiki en ambos idiomas, complementado con fineweb-edu y fineweb-2-edu-japanese. El ajuste supervisado (SFT) se realizo sobre el dataset japones de conversacion Magpie de LLM-jp, con 131.195 conversaciones y 16.400 pasos; la perdida de validacion fue de 1,8845 y la perplejidad de 6,58. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con enfasis en japones por el dataset de SFT empleado.
- Razonamiento basico y respuesta a instrucciones conversacionales de un solo turno o multi-turno corto.
- Capacidad limitada de codigo y matematicas (no se documentan resultados especificos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a ja y en.
- Capacidad especial: ejecucion en CPU sin GPU, gracias a su tamano contenido y su diseno de inferencia ligera.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de chatbots en japones en entornos sin GPU: el modelo puede gestionar conversaciones cortas de hasta 512 tokens en una CPU convencional usando PyTorch, lo que permite validar flujos conversacionales antes de escalar a modelos mayores.
- Experimentacion educativa con arquitecturas MoE y looped transformer: investigadores pueden estudiar el comportamiento del enrutamiento de 2 de 42 expertos y la repeticion de bloques compartidos en un modelo de solo 1,54B de parametros.
- Asistentes de escritorio offline en japones: al ejecutarse en CPU sin dependencias de servicios en la nube, encaja en aplicaciones de escritorio o embebidas con presupuesto de memoria reducido.
- Generacion de respuestas breves para formularios o FAQs en japones: con contexto de 512 tokens es adecuado para tareas de respuesta corta donde no se requiere memoria conversacional extensa.
- Evaluacion comparativa de tecnicas de eficiencia: sirve como referencia para medir latencia y throughput de un Looped MoE en CPU frente a modelos densos de tamano similar.
- Fines docentes y de divulgacion: util para demostrar el ciclo completo de preentrenamiento, SFT y despliegue en CPU con licencia MIT, sin costes de infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion (1,8845) y la perplejidad (6,58) sobre el conjunto de validacion de SFT.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en BF16 los pesos ocupan aproximadamente 3,1 GB en disco (tamano del repo), por lo que en memoria se requiere un orden similar mas overhead.
- GPU recomendadas: no se documentan; el modelo esta disenado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4 GB de memoria si se carga en BF16, aunque no es el objetivo del modelo.
- Opciones de despliegue: PyTorch + Safetensors + Tokenizers con el script `engine.py` incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El autor sugiere limitar los hilos de CPU con `torch.set_num_threads(2)` en el ejemplo de uso.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (Looped MoE de ~1,5B orientado a CPU con contexto de 512 tokens y licencia MIT).

## Limitaciones y advertencias

- Modelo explicitamente experimental: el autor advierte de repeticiones de expresiones, desviaciones del tema y respuestas con problemas de seguridad o exactitud.
- Ventana de contexto muy reducida (512 tokens), insuficiente para conversaciones largas, documentos o razonamiento multi-paso.
- Riesgo elevado de alucinacion y de respuestas incorrectas, especialmente fuera del dominio conversacional japones.
- Sesgos conocidos: no documentados, pero al entrenarse con fineweb-edu, finewiki y Magpie puede heredar sesgos de esas fuentes.
- Cobertura limitada a japones e ingles; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Licencia MIT: permite uso comercial, pero la calidad experimental del modelo desaconseja su uso en produccion sin evaluacion previa.
- Sin soporte documentado de tool calling, agentes ni cuantizacion, lo que limita su integracion en pipelines modernos.
- Cero descargas y cero likes en el momento de la ficha: no existe validacion de la comunidad sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alfredplpl/meguru-cpu-1p54b-magpie
- Dataset de SFT Magpie de LLM-jp: https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb-2-Edu-Japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- Dataset FineWiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
