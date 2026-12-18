# EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF

## Resumen

Evaryx-Vortex-Coder-7B-GGUF es un modelo de lenguaje conversacional especializado en codigo, publicado por EvaryxTechnologies en formato GGUF para su uso con llama.cpp y Ollama. Los metadatos del Hub y el nombre del archivo de pesos (`Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`) indican que deriva de Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) ajustado mediante fine-tuning y convertido a GGUF con Unsloth.

El modelo se distribuye como un unico archivo cuantizado en Q4_K_M dentro de un repositorio de 4,7 GB, pensado para ejecutarse en GPU de consumo y en entornos de inferencia local. La model card es minima: no documenta dataset de entrenamiento, hiperparametros, licencia ni idiomas, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un lanzamiento muy reciente o de escasa difusion.

Su relevancia practica reside en que empaqueta un modelo de codigo de 7B en un formato listo para `llama-cli` y Ollama, con soporte de plantilla Jinja (`--jinja`), lo que facilita el despliegue en estaciones de trabajo sin infraestructura de servidores dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, segun tags `qwen2` y nombre del archivo de pesos) |
| Parametros totales | 7.615.616.512 (aprox. 7,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (un archivo `Qwen2.5-Coder-7B-Instruct.Q4_K_M.gguf`, repo de 4,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen2, con 7.615.616.512 parametros totales segun los metadatos del Hub. El nombre del archivo de pesos y los tags (`qwen2`) apuntan a Qwen2.5-Coder-7B-Instruct como modelo base, sobre el que EvaryxTechnologies habria aplicado un fine-tuning y posteriormente la conversion a GGUF.

El proceso de ajuste y conversion se realizo con Unsloth, segun declara la model card, que menciona un entrenamiento "2x faster" con dicha libreria. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen2.5-Coder-7B-Instruct (la model card no detalla capacidades especificas del fine-tuning).
- Uso conversacional: el tag `conversational` y la instruccion de ejecucion con `--jinja` indican soporte de plantilla de chat.
- Ejecucion local via llama.cpp (`llama-cli -hf EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF --jinja`) y via Ollama (se incluye un Modelfile).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible. La model card incluye una linea generica para modelos multimodales (`llama-mtmd-cli`), pero no confirma que este modelo lo sea.

## Casos de uso

- Asistente de codigo en local para desarrolladores: el modelo puede cargarse con `llama-cli -hf ... --jinja` en una estacion de trabajo y usarse para completar, explicar o refactorizar codigo sin enviar datos a servicios externos, gracias a su formato GGUF Q4_K_M de unos 4,7 GB.
- Integracion en Ollama para prototipado rapido: el repositorio incluye un Modelfile, lo que permite levantar un endpoint conversacional local con `ollama run` y consumirlo desde scripts o editores.
- Generacion de codigo en pipelines de desarrollo: al ser compatible con endpoints (`endpoints_compatible`), puede exponerse tras un servidor compatible con la API de OpenAI y conectarse a herramientas de CI/CD o revision de codigo.
- Chat tecnico de soporte a programacion: su naturaleza conversacional y su base Qwen2.5-Coder-Instruct permiten mantener dialogos multi-turno sobre APIs, errores de compilacion o diseno de algoritmos en entornos con recursos limitados.
- Educacion y formacion en programacion: al ejecutarse en GPU de consumo, es adecuado para entornos docentes donde se quiere un asistente de codigo sin dependencia de la nube.
- Evaluacion de fine-tunings comunitarios: investigadores pueden comparar este ajuste de Qwen2.5-Coder-7B frente al modelo base en tareas de codigo, usando el mismo runtime llama.cpp y la misma cuantizacion Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 4,7 GB en disco; se estima un consumo de VRAM en torno a 5-6 GB incluyendo cache KV y overhead del runtime, dependiendo de la longitud de contexto configurada (dato no confirmado en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de cuantizacion, cabria en GPU de consumo con 8 GB o mas de VRAM, y en GPUs de datacenter como A100 o H100, aunque el autor no publica requisitos.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090), aunque no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-cli -hf EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF --jinja`) y Ollama (Modelfile incluido). Otros runtimes GGUF como LM Studio o servidores compatibles con llama.cpp no se mencionan explicitamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evaryx-Vortex-Coder-7B-GGUF | 7,6B | No disponible | GGUF (Q4_K_M) | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-Coder-7B-Instruct | 7,6B (aprox.) | No disponible en la informacion proporcionada | Safetensors, GGUF oficial | No disponible en la informacion proporcionada | Hugging Face (modelo base referenciado) |
| Alternativas de codigo 7B (p. ej. otros fine-tunings GGUF de Qwen2.5-Coder) | ~7B | No disponible | GGUF | Variable | Hugging Face |

La comparativa se limita a lo verificable: este modelo es un fine-tuning empaquetado en GGUF de Qwen2.5-Coder-7B-Instruct, por lo que su comportamiento esperado parte del modelo base, sin datos publicados que permitan cuantificar la mejora o el deterioro introducidos por el ajuste.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-Coder-7B-Instruct, heredaria los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni evaluaciones publicadas por el autor.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados en la informacion disponible.
- Restricciones de licencia: la licencia no esta declarada en el repositorio; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base (Qwen2.5-Coder-7B-Instruct) y la del propio ajuste.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, la model card es minima y no hay informacion sobre dataset de entrenamiento, evaluacion ni mantenimiento; se recomienda tratar el modelo como experimental y validarlo con pruebas propias. Solo se publica una cuantizacion (Q4_K_M), sin variantes de mayor o menor precision. La model card incluye instrucciones genericas para modelos multimodales que no estan confirmadas para este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Vortex-Coder-7B-GGUF
- Unsloth (libreria usada para fine-tuning y conversion): https://github.com/unslothai/unsloth
- Imagen de Unsloth referenciada en la model card: https://raw.githubusercontent.com/unslothai/unsloth/main/images/unsloth%20made%20with%20love.png
