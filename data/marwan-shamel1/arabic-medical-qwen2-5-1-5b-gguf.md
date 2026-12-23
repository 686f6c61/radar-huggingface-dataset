# marwan-shamel1/arabic-medical-qwen2.5-1.5b-gguf

## Resumen

`arabic-medical-qwen2.5-1.5b-gguf` es un artefacto cuantizado en formato GGUF de un modelo de lenguaje especializado en asistencia medica en arabe. Lo publica el usuario de Hugging Face `marwan-shamel1` y se construye a partir del modelo base `Qwen/Qwen2.5-1.5B-Instruct`, al que se le aplica un adaptador LoRA (entrenado con QLoRA) publicado en el repositorio `marwan-shamel1/arabic-medical-qwen2.5-1.5b-lora`, que despues se fusiona y se convierte a GGUF con llama.cpp.

El modelo resuelve el caso de uso de inferencia en CPU o en hardware muy modesto para consultas medicas en arabe, con un unico fichero de 986 MB (934,69 MiB) cuantizado en Q4_K_M a 5,08 bits por peso (BPW). El autor reporta unos 12 segundos para generar una respuesta de 150 tokens usando 4 hilos de CPU con llama-cpp-python. Es relevante como ejemplo de despliegue ligero y local de un asistente medico en arabe, aunque el propio autor advierte que se trata de un ejercicio de calidad de datos de entrenamiento y no de un producto medico revisado clinicamente.

El modelo tiene 1.500 millones de parametros (heredados del base Qwen2.5-1.5B-Instruct), soporta conversacion multi-turno y esta etiquetado como compatible con endpoints. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; no se detalla en la informacion disponible) |
| Parametros totales | 1.500 millones (base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (5,08 BPW), unico fichero `med-q4km.gguf` |
| Idiomas soportados | arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamano del repo 1,0 GB; fichero `med-q4km.gguf` de 986 MB; tags `gguf`, `llama.cpp`, `arabic`, `medical`, `qlora`, `endpoints_compatible`, `conversational`; creado el 2026-12-23; 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parametros. Sobre ese base se entreno un adaptador LoRA con QLoRA, publicado de forma separada en `marwan-shamel1/arabic-medical-qwen2.5-1.5b-lora`. El artefacto GGUF se obtiene fusionando el adaptador en el modelo base, convirtiendo el resultado a GGUF y cuantizando a Q4_K_M con llama.cpp. El autor indica que el repositorio del adaptador permanece sin cambios y que este GGUF es un artefacto derivado independiente.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco describe innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El unico dato de rendimiento de entrenamiento es la referencia del autor a que las cifras medidas antes y despues del ajuste se describen en la model card del adaptador, que no esta incluida en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en arabe, orientada a consultas de caracter medico.
- Conversacion multi-turno (etiqueta `conversational` en el repositorio).
- Asistencia medica informativa: el autor la describe como informacion general, no como diagnostico.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Inferencia en CPU mediante llama-cpp-python y llama.cpp.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistencia informativa en arabe en entornos sin GPU: el modelo cabe en un fichero de 986 MB y el autor reporta unos 12 segundos por respuesta de 150 tokens en 4 hilos de CPU, lo que lo hace viable en portatiles, Raspberry Pi o servidores sin acelerador.
- Chatbot de orientacion sanitaria de primer nivel en arabe: puede gestionar conversaciones multi-turno para resolver dudas generales (sintomas, habitos, informacion sobre enfermedades) con la advertencia de que no sustituye a un profesional.
- Educacion y divulgacion medica en arabe: generacion de explicaciones sencillas sobre terminos o procedimientos para pacientes araboparlantes, integrado en una aplicacion web o movil con backend llama.cpp.
- Prototipado rapido de asistentes clinicos en investigacion: al ser un artefacto GGUF ligero y con licencia Apache 2.0, sirve para experimentar con tecnicas de RAG sobre guias clinicas en arabe antes de escalar a modelos mayores.
- Despliegue en entornos con requisitos de privacidad: la inferencia local en CPU permite procesar consultas medicas sin enviar datos a servicios en la nube.
- Traduccion y reformulacion de material medico arabe: el ajuste sobre datos medicos puede aprovecharse para simplificar textos tecnicos o adaptar folletos sanitarios a lenguaje llano.
- Evaluacion comparativa de cuantizacion: el fichero Q4_K_M a 5,08 BPW sirve como referencia para medir la perdida de calidad frente al modelo base en fusion con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del artefacto GGUF remite a la model card del adaptador para las cifras medidas antes y despues del ajuste, pero esos datos no aparecen en la informacion proporcionada. El unico dato de rendimiento explicito es la latencia reportada por el autor: aproximadamente 12 segundos para una respuesta de 150 tokens con 4 hilos de CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 986 MB (934,69 MiB), por lo que la memoria necesaria ronda 1 GB mas el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: no se especifican; el modelo esta disenado para inferencia en CPU con llama-cpp-python.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090, etc.) con amplio margen, y tambien en GPUs integradas o en CPU pura.
- Opciones de despliegue: llama.cpp, llama-cpp-python, y cualquier runtime compatible con GGUF (Ollama, entre otros). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: unos 12 segundos para 150 tokens con 4 hilos de CPU, segun el autor (aproximadamente 12,5 tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arabic-medical-qwen2.5-1.5b-gguf` | 1.500 M | no disponible | latencia ~12 s / 150 tokens en 4 hilos CPU | Apache 2.0 | GGUF en HF (0 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1.500 M | no disponible en la informacion | no disponible | Apache 2.0 | ampliamente disponible |
| `arabic-medical-qwen2.5-1.5b-lora` (adaptador) | adaptador LoRA sobre 1.500 M | no disponible | no disponible | Apache 2.0 (segun el repositorio) | LoRA en HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento del modelo ajustado frente al base. La comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El autor advierte explicitamente de que se trata de calidad de datos de entrenamiento y no de un producto medico, y de que nada ha sido revisado por un clinico.
- El modelo a veces inventa detalles que el usuario no ha proporcionado y sus diagnosticos diferenciales no siempre son correctos.
- Riesgo de alucinacion en un dominio sensible como el medico, donde una respuesta erronea puede causar dano; no debe usarse como sustituto de atencion profesional.
- La model card incluye una advertencia en arabe indicando que la informacion es general, no un diagnostico y no reemplaza la visita al medico.
- Solo se declara soporte de arabe (`ar`); no hay informacion sobre calidad en otros idiomas.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la advertencia del autor sobre la falta de revision clinica desaconseja su uso en produccion sanitaria sin validacion adicional.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/marwan-shamel1/arabic-medical-qwen2.5-1.5b-gguf
- Repositorio del adaptador LoRA: https://huggingface.co/marwan-shamel1/arabic-medical-qwen2.5-1.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- llama-cpp-python: https://github.com/abetlen/llama-cpp-python
