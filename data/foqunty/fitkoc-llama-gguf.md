# foqunty/fitkoc-llama-gguf

## Resumen

FitCoach es un ajuste fino (LoRA fusionado) de Llama-3.2-3B-Instruct orientado a un unico caso de uso: actuar como entrenador personal y nutricionista conversacional en turco coloquial. Lo desarrolla el usuario foqunty y se distribuye como cuantizacion GGUF q4_k_m de 2,0 GB, lista para ejecutarse en Ollama y llama.cpp. El modelo base original tiene 3.212.749.888 parametros y se publica bajo licencia Llama 3.2.

La relevancia del modelo es acotada y muy especifica: no es un modelo de proposito general, sino una demostracion de ajuste fino con tool calling sobre un system prompt fijo en turco y cuatro esquemas de herramientas (presumiblemente relacionadas con registro de entrenamientos, dietas o calculo de metricas). Su interes practico esta en el patron de despliegue: LoRA pequeno, fusion con el base, cuantizacion a 4 bits y publicacion en formato Ollama, un flujo reproducible para prototipos de asistentes verticales.

No hay informacion publica sobre arquitectura detallada, composicion del dataset de entrenamiento ni resultados de benchmarks. La model card remite a la ficha del LoRA y al repositorio de codigo para esos detalles, que no estan incluidos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, herencia del modelo base) |
| Parametros totales | 3.212.749.888 (3,2 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama-3.2-3B-Instruct, no confirmada en la ficha) |
| Tipos de cuantizacion | GGUF q4_k_m (unica publicada en el repo) |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,0 GB |
| Modelo base | foqunty/fitkoc-llama-lora (LoRA fusionado sobre Llama-3.2-3B-Instruct) |
| Descargas | 169 |
| Compatibilidad de endpoints | endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, disenado por Meta para instrucciones multilingues. Sobre esa base se entreno un LoRA (adaptador de bajo rango) que posteriormente se fusiono con los pesos originales y se cuantizo a GGUF q4_k_m. No se dispone de informacion sobre el rango del LoRA, el numero de pasos de entrenamiento, el volumen de tokens del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

La innovacion tecnica destacable, segun la model card, es el uso de un system prompt fijo en turco junto con cuatro esquemas de herramientas (tool calling). El autor advierte de un detalle critico para produccion: la plantilla de chat que Ollama aplica por defecto a este GGUF difiere de la plantilla de Llama 3.2 usada durante el entrenamiento. Para tool calling correcto hay que renderizar los prompts con la plantilla de entrenamiento (`chat_template.jinja` del repo del LoRA) y usar el modo raw de Ollama, tal como se documenta en el script de evaluacion del repositorio de codigo.

## Capacidades

- Generacion de texto conversacional en turco coloquial, con tono de entrenador personal y nutricionista.
- Tool calling / function calling con cuatro esquemas de herramientas predefinidos (registro de entrenamientos, nutricion u otras funciones del dominio fitness, segun la model card).
- Razonamiento multi-turno dentro del dominio de fitness y nutricion, limitado por el system prompt fijo.
- Capacidades de codigo, matematicas avanzadas, vision y audio: no disponibles en este ajuste (el modelo base no es multimodal y el LoRA no las entrena).
- Multilingue: limitado practicamente al turco; el resto de idiomas del base probablemente degradados por el ajuste.
- Modo thinking: no disponible.

## Casos de uso

- Asistente de gimnasio en turco para usuarios finales: el modelo gestiona conversaciones multi-turno sobre rutinas y dietas, con tool calling para registrar series, repeticiones o comidas en un backend. Adecuado por su entrenamiento especifico en ese dominio y su bajo coste de inferencia.
- Prototipo de chatbot vertical en Ollama: despliegue local con `ollama run hf.co/foqunty/fitkoc-llama-gguf:Q4_K_M` para validar la experiencia de usuario antes de invertir en un modelo mayor.
- Base para fine-tuning de otros dominios: el flujo LoRA + fusion + GGUF q4_k_m sirve como plantilla reproducible para asistentes verticales en otros idiomas o sectores.
- Integracion en aplicaciones moviles o de escritorio: con 2,0 GB en q4_k_m, el modelo cabe en dispositivos con 4-8 GB de RAM y puede empaquetarse en apps offline de fitness.
- Evaluacion de pipelines de tool calling: util como caso de prueba para medir la fiabilidad de function calling en modelos de 3B y comparar plantillas de chat (Ollama nativa frente a plantilla de entrenamiento en modo raw).
- Generacion de contenido de nutricion y ejercicio en turco: borradores de planes de comidas o rutinas semanales que un humano revisa antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del LoRA (`foqunty/fitkoc-llama-lora`) y al repositorio de codigo para la evaluacion, pero esos datos no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion q4_k_m (2,0 GB de pesos mas overhead de contexto y cache KV). Con contexto largo, la cache KV puede anadir varios cientos de MB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060, GTX 1660). Para mayor throughput, RTX 4090 o A100/H100 no aportan ventaja significativa a este tamano; el cuello de botella es la memoria, no el computo.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas, y tambien en CPU con 4-8 GB de RAM.
- Opciones de despliegue: Ollama (recomendado por el autor), llama.cpp, y servidores compatibles con endpoints OpenAI (`endpoints_compatible`). vLLM y TGI no son opciones directas para GGUF sin conversion previa.
- Latencia y throughput estimados: no disponibles. En una GPU consumer moderna, un modelo de 3B en q4_k_m suele generar decenas de tokens por segundo, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| foqunty/fitkoc-llama-gguf | 3,2B | no disponible | tr | Llama 3.2 | GGUF q4_k_m | Ajuste vertical de fitness con tool calling en turco |
| Llama-3.2-3B-Instruct (Meta) | 3,2B | 128k (segun Meta) | multilingue | Llama 3.2 | safetensors, GGUF | Base general; sin ajuste de dominio ni herramientas especificas |
| Qwen2.5-3B-Instruct | 3,1B | 32k (segun Qwen) | multilingue | Apache 2.0 | safetensors, GGUF | Alternativa general con tool calling nativo y licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8k (segun Google) | multilingue | Gemma Terms | safetensors, GGUF | Alternativa mas pequena; sin enfoque en turco ni fitness |

La comparativa es orientativa: no hay benchmarks publicados del modelo FitCoach que permitan contrastar calidad frente a estas alternativas. La ventaja del modelo de foqunty es la especializacion en turco y fitness; su desventaja, la licencia Llama 3.2 y la ausencia de datos de evaluacion.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado con un system prompt fijo en turco y cuatro herramientas; fuera de ese contexto su comportamiento puede degradarse de forma impredecible.
- Riesgo de alucinacion en recomendaciones de salud: al ser un modelo de 3B ajustado con LoRA, puede generar consejos nutricionales o de entrenamiento incorrectos o peligrosos. No debe usarse como sustituto de consejo medico o profesional.
- Plantilla de chat: la plantilla de Ollama difiere de la de entrenamiento; el tool calling puede fallar si no se usa el modo raw con la plantilla correcta. Es un caveat critico para produccion.
- Idioma: solo turco; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea pobre.
- Licencia Llama 3.2: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion y de nombrar el modelo "Llama" en productos derivados). Revisar los terminos antes de un despliegue comercial.
- Sin benchmarks ni evaluacion publica de calidad, seguridad o sesgos.
- Sesgos conocidos: no documentados. Al heredar el base de Meta y un ajuste en turco, puede reproducir sesgos de genero o culturales del corpus de entrenamiento.
- Contexto: no confirmado en la ficha; asumir el del base (128k segun Meta) es arriesgado sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foqunty/fitkoc-llama-gguf
- LoRA base: https://huggingface.co/foqunty/fitkoc-llama-lora
- Repositorio de codigo y evaluacion: https://github.com/foqunty/fitkoc-finetune
- Script de evaluacion en Ollama: https://github.com/foqunty/fitkoc-finetune/blob/main/scripts/eval_ollama.py
- Modelo base original (Meta Llama 3.2): https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
