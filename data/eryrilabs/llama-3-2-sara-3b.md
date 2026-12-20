# EryriLabs/Llama-3.2-SARA-3b

## Resumen

Llama-3.2-SARA-3b es un ajuste fino de Llama 3.2 3B, desarrollado por EryriLabs (proyecto personal de Dwain Barnes), concebido como SARA (Security Awareness and Resilience Assistant). Su objetivo es actuar como un asistente conversacional de ciberseguridad básica, disenado para funcionar de forma offline en portatiles de gama baja mediante cuantizacion de 4 bits.

El modelo parte de `unsloth/Llama-3.2-3B-bnb-4bit` y se ha entrenado sobre un dataset propio de preguntas y respuestas centrado en fundamentos de seguridad digital, como creacion de contrasenas robustas o activacion de la verificacion en dos pasos. El ajuste se realizo en unos 10 minutos sobre una NVIDIA RTX 4090 con 32 GB de RAM, empleando Unsloth y la libreria TRL de Hugging Face.

Su relevancia es limitada: se trata de una publicacion experimental de un proyecto personal, con 28 descargas y sin datos publicados de benchmarks. Es util como ejemplo de ajuste ligero con cuantizacion de 4 bits para despliegue en hardware modesto, pero no esta pensado para asesoramiento profesional en ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bnb-4bit (entrenamiento e inferencia); el repo contiene safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | unsloth/Llama-3.2-3B-bnb-4bit |

## Arquitectura y entrenamiento

SARA hereda la arquitectura de Llama 3.2 3B, un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE, en su variante cuantizada en 4 bits de Unsloth. El ajuste se realizo con precision mixta y cuantizacion bnb-4bit, un regimen que reduce el consumo de memoria durante el entrenamiento y permite desplegar el modelo en portatiles de bajas prestaciones.

El entrenamiento empleo un dataset propio de preguntas y respuestas sobre ciberseguridad basica (contrasenas seguras, verificacion en dos pasos y temas similares). No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO. El proceso completo duro aproximadamente 10 minutos en una RTX 4090 con un Intel i9 12900K y 32 GB de RAM. El autor indica que se recomienda un ajuste adicional para mejorar la profundidad conversacional y la robustez ante entradas variadas.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre ciberseguridad basica.
- Respuestas breves y accionables para usuarios sin conocimientos tecnicos avanzados.
- Funcionamiento offline en hardware de baja gama gracias a la cuantizacion de 4 bits.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles: el modelo esta etiquetado unicamente para ingles.
- No se documentan capacidades especiales como modo de razonamiento, vision o audio.

## Casos de uso

- Asistente educativo offline de ciberseguridad: el modelo puede responder preguntas frecuentes sobre contrasenas, verificacion en dos pasos o higiene digital en un portatil sin conexion a internet, gracias a su cuantizacion de 4 bits y su tamano reducido.
- Formacion basica en seguridad para empleados: puede integrarse en una aplicacion interna que plantee preguntas tipo test o resuelva dudas sencillas, siempre como material complementario y no como sustituto de formacion formal.
- Prototipo de chatbot de concienciacion: util para validar flujos conversacionales y prompts en un entorno de desarrollo antes de invertir en un modelo mayor, dado su bajo coste de inferencia.
- Demostracion de ajuste fino con Unsloth: sirve como referencia reproducible de un pipeline de fine-tuning de 4 bits en menos de una hora sobre una GPU de consumo.
- Apoyo a guias de seguridad domesticas: puede generar borradores de consejos para blogs o folletos internos, que despues deben revisarse manualmente por un especialista.
- Pruebas de despliegue en hardware limitado: permite medir latencia y consumo de memoria de un modelo de 3B cuantizado en portatiles con GPU integrada o CPU, como paso previo a elegir un modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el modelo se evaluo con un conjunto de preguntas comunes de ciberseguridad usando como metrica la precision de las respuestas, y concluye que "funciona adecuadamente para su proposito previsto, con margen de mejora en el manejo de respuestas y la variabilidad de entradas". No se aportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 a 3 GB con cuantizacion de 4 bits; en precision FP16 completa, aproximadamente 7,2 GB.
- GPU recomendadas: NVIDIA RTX 4090 (la usada para el entrenamiento), A100 o H100 para despliegues con mayor concurrencia; para inferencia local bastan GPUs de gama media como RTX 3060 o superiores.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB de VRAM o mas usando la variante cuantizada; tambien es viable en CPU con llama.cpp.
- Opciones de despliegue: transformers con `device_map="auto"` (ejemplo oficial de la model card), llama.cpp, Ollama y vLLM para la variante completa en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-SARA-3b | 3,6B | No disponible | Sin benchmarks publicados | llama3.2 | Hugging Face, 28 descargas |
| Llama 3.2 3B Instruct | 3,2B | 128K tokens (segun documentacion de Meta) | Benchmarks publicados por Meta | llama3.2 | Amplia, oficial |
| Qwen2.5 3B Instruct | 3,1B | 32K tokens (segun documentacion de Alibaba) | Benchmarks publicados por Alibaba | Apache 2.0 | Amplia, oficial |
| Phi-3.5 Mini Instruct | 3,8B | 128K tokens (segun documentacion de Microsoft) | Benchmarks publicados por Microsoft | MIT | Amplia, oficial |

SARA es un ajuste especializado de Llama 3.2 3B; los modelos comparables de la misma categoria (3B) ofrecen contextos y licencias mas permisivas, pero ninguno esta orientado especificamente a ciberseguridad basica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Llama 3.2 3B hereda los sesgos del modelo base y de su dataset de ajuste, que no se describe en detalle.
- Riesgo de alucinacion: alto en un dominio como la ciberseguridad, donde el modelo puede generar consejos plausibles pero incorrectos; el autor recomienda considerarlo una herramienta educativa y no un sustituto de asesoramiento profesional.
- Limitaciones de contexto e idioma: solo ingles; la longitud de contexto no se especifica y el modelo esta optimizado para respuestas cortas.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (politica de uso aceptable de Meta) y requisitos de atribucion; debe revisarse antes de cualquier uso comercial.
- Caveats para produccion: el autor lo declara como publicacion independiente de hobby y "AS IS, USE AT YOUR OWN RISK"; no se recomienda para asesoramiento de ciberseguridad profesional o critico, y el propio autor indica que requiere mas ajuste para manejar entradas diversas.
- La model card aparece truncada en la seccion de descargo de responsabilidad, por lo que las condiciones completas de uso no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/Llama-3.2-SARA-3b
- Articulo del autor sobre SARA: https://www.eryrilabs.co.uk/post/building-sara-a-lightweight-cybersecurity-assistant-for-everyday-laptops
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
