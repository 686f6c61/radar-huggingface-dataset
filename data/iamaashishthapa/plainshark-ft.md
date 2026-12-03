# iamaashishthapa/plainshark-ft

## Resumen

plainshark-ft es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct especializado en una tarea muy concreta: traducir descripciones en ingles natural a filtros de visualizacion de Wireshark y tshark. Lo desarrolla el usuario iamaashishthapa y se distribuye como GGUF cuantizado en Q4_K_M, con un tamano aproximado de 940 MB, pensado para ejecutarse en CPU de forma totalmente offline. El modelo alimenta la herramienta de linea de comandos `plainshark`, disponible en PyPI.

La relevancia del modelo esta en su enfoque vertical: en lugar de competir en capacidades generales, optimiza una tarea de dominio especifico (analisis de trafico de red) donde los modelos genericos fallan con frecuencia. Segun la model card, pasa de un 50% de acierto del Qwen base sin ajustar a un 92% en campos comunes, medido ejecutando cada filtro generado contra capturas reales en lugar de usar un juez LLM.

Arquitectonicamente hereda la estructura transformer decoder-only de Qwen2.5-Coder-1.5B, con 1.543.714.304 parametros totales. El ajuste se realizo mediante LoRA (r=32, alpha=64) sobre pares sinteticos de lenguaje natural a filtro y pares reales extraidos del diccionario de campos de Wireshark. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (entrenado sobre instrucciones en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 2.0 GB; el fichero Q4_K_M ocupa ~940 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 32 y alpha 64, tras lo cual los adaptadores se fusionaron con los pesos base, se convirtieron con las herramientas de llama.cpp y se cuantizaron a Q4_K_M.

Los datos de entrenamiento combinan pares sinteticos de lenguaje natural a filtro de visualizacion con pares reales derivados del diccionario de campos propio de Wireshark (`tshark -G fields`). No se especifica el numero de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La evaluacion se realizo ejecutando cada filtro generado contra capturas reales y comprobando que seleccionaba exactamente los paquetes correctos, sin emplear un juez LLM.

## Capacidades

- Generacion de filtros de visualizacion de Wireshark y tshark a partir de descripciones en ingles natural.
- Cobertura fuerte de campos comunes de protocolo (segun la model card, 92% de acierto).
- Generalizacion razonable a campos no vistos presentes en pcaps reales (~92-100% segun la model card).
- Ejecucion offline en CPU con un footprint de ~940 MB en Q4_K_M.
- Integracion con la CLI `plainshark` para consultas puntuales, busqueda en capturas (`grep`) y captura en vivo (`watch`).
- Servible directamente con `llama-server` de llama.cpp usando `--jinja`.
- Soporte de conversacion multi-turno heredado de la base Instruct.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Analisis forense de red: un analista describe en ingles lo que busca ("failed TLS handshakes") y obtiene un filtro ejecutable que puede aplicar sobre un pcap, reduciendo el tiempo de construccion manual de expresiones de filtro.
- Triaje de incidentes: durante una respuesta a incidentes, el equipo puede traducir rapidamente hipotesis a filtros y aplicarlos sobre capturas historicas sin depender de conectividad externa, gracias a la ejecucion offline en CPU.
- Formacion y onboarding: analistas junior pueden aprender la sintaxis de filtros de Wireshark viendo la traduccion de descripciones en lenguaje natural a filtros validos.
- Automatizacion en pipelines de seguridad: la CLI `plainshark grep` permite incorporar busquedas semanticas sobre pcaps en scripts de analisis por lotes.
- Monitorizacion en vivo: el subcomando `watch` traduce una descripcion a un filtro y lo aplica a captura en tiempo real, util para laboratorios y entornos de pruebas.
- Despliegue en hardware modesto: al ocupar ~940 MB en Q4_K_M y correr en CPU, puede ejecutarse en portatiles o contenedores ligeros dentro de entornos air-gapped donde no se permite enviar trafico a servicios en la nube.
- Educacion en redes: sirve como ejemplo practico de ajuste fino de un modelo pequeno para una tarea de dominio, con evaluacion basada en ejecucion real de los filtros.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos ejecutando cada filtro generado contra capturas reales en un benchmark de 42 tareas:

| Modelo / metodo | Campos comunes | Campos no vistos (pcaps reales) | Protocolo retenido |
|---|---|---|---|
| Baseline por palabras clave | 31% | 0% | no disponible |
| Qwen-1.5B sin ajustar | 50% | 17% | no disponible |
| plainshark-ft | 92% | ~92-100% | 0/4 (SCTP) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal; el modelo esta pensado para CPU. En Q4_K_M ocupa ~940 MB, por lo que cabe en cualquier GPU de consumo con al menos 2 GB de VRAM si se desea acelerar.
- GPU recomendadas: no se especifican; cualquier GPU con soporte CUDA/ROCm/Metal y >=2 GB de memoria puede alojar el modelo cuantizado.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y similares, asi como en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server -m plainshark-ft-q4.gguf --jinja`), la CLI `plainshark` (instalable con `pipx install plainshark`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plainshark-ft | 1.543 M | no disponible | Filtros Wireshark/tshark | Apache-2.0 | GGUF en HF + CLI |
| Qwen2.5-Coder-1.5B-Instruct | 1.543 M | 32.768 tokens (modelo base) | Codigo e instrucciones generales | Apache-2.0 | Safetensors y GGUF en HF |
| Modelos genericos de 1-3B (p. ej. Llama 3.2 1B, Phi-3-mini) | 1.200-3.800 M | variable | Proposito general | licencias variables | HF |

La comparativa con alternativas especializadas en filtros de red no esta disponible: no se conocen en la informacion proporcionada otros modelos publicos dedicados a esta tarea.

## Limitaciones y advertencias

- Debil en logica booleana compuesta: la propia model card reconoce este punto como limitacion.
- Falla en protocolos no vistos durante el entrenamiento: el protocolo retenido SCTP obtiene 0/4 en la evaluacion.
- Aprende patrones, no reglas: la model card advierte explicitamente que "aprende patrones, no numeros magicos", por lo que puede producir filtros sintacticamente validos pero semanticamente incorrectos.
- Riesgo de alucinacion: puede inventar nombres de campos o valores que no existen en el diccionario de Wireshark; conviene validar los filtros antes de aplicarlos en produccion.
- Idioma: el entrenamiento y los ejemplos estan en ingles; el rendimiento en castellano no esta documentado.
- Contexto: no se especifica la longitud de contexto efectiva tras el ajuste; el modelo base soporta 32.768 tokens, pero no hay garantia de que el ajuste preserve ese comportamiento.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Madurez: el repositorio tiene 0 likes y 771 descargas en el momento de la consulta; se trata de un proyecto pequeno sin validacion independiente conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaashishthapa/plainshark-ft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Paquete CLI en PyPI: https://pypi.org/project/plainshark/
- Documentacion de campos de Wireshark (`tshark -G fields`): https://www.wireshark.org/docs/man-pages/tshark.html
- llama.cpp: https://github.com/ggerganov/llama.cpp
