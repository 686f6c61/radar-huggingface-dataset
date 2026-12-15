# aaljuaid97/qwen3-4b-arabic-banking-gguf

## Resumen

`aaljuaid97/qwen3-4b-arabic-banking-gguf` es un ajuste fino del modelo Qwen3-4B-Instruct-2507 orientado a banca en arabe, con soporte para dialecto saudí y arabe estandar moderno (MSA). El modelo recibe el mensaje de un cliente bancario y produce una unica decision en JSON: invocar una de 10 herramientas bancarias, solicitar valores faltantes, rechazar un valor invalido o no usar herramienta. Lo publica el usuario `aaljuaid97` bajo licencia Apache 2.0 y se distribuye en formato GGUF para ejecutarse en CPU con Ollama o llama.cpp.

El modelo esta pensado para despliegue ligero: el archivo Q8_0 ocupa 4,3 GB y el Q4_K_M 2,5 GB, lo que permite inferencia en un portatil sin GPU (se reporta una mediana de 10,2 s por turno en un Intel i7-1255U con 16 GB de RAM). La relevancia actual radica en que combina tool calling estructurado en un idioma y dominio poco cubiertos, con un tamano de 4.022.468.096 parametros que cabe en hardware de consumo.

El ajuste se realizo con LoRA sobre el modelo base y se fusiono antes de la conversion a GGUF. El autor reporta una precision por turno del 90,1% en Q8_0 y del 89,4% en Q4_K_M sobre un conjunto de prueba propio de 151 turnos, frente al 59,6% del modelo base con un prompt fuerte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); detalles finos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4,3 GB) y Q4_K_M (2,5 GB) en GGUF |
| Idiomas soportados | arabe (dialecto saudí y MSA) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parametros. Sobre esa base se aplico un ajuste con LoRA orientado a una tarea concreta de enrutamiento a herramientas bancarias en arabe. El adaptador LoRA y la model card completa se publican por separado en `aaljuaid97/qwen3-4b-arabic-banking-lora`; la version GGUF aqui descrita corresponde al modelo fusionado y convertido.

El entrenamiento se centra en un formato de salida estricto: el modelo debe emitir una decision JSON que seleccione una de 10 herramientas, pida datos faltantes, rechace valores invalidos o no invoque ninguna herramienta. El autor indica que la evaluacion se hizo sobre un "golden test" de 151 turnos y que la seleccion de cuantizacion se fijo con una regla previa a los resultados: el archivo mas pequeno dentro de un punto del modelo sin convertir, o Q8_0 en su defecto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en arabe, tanto en dialecto saudí como en arabe estandar moderno.
- Tool calling / function calling estructurado: selecciona una de 10 herramientas bancarias y devuelve JSON.
- Gestion de conversaciones multi-turno con historial, segun el prompt construido por `src/prompting.py`.
- Solicitud de valores faltantes cuando la peticion del cliente esta incompleta.
- Rechazo de valores invalidos en los argumentos de la herramienta.
- Modo "sin herramienta" para mensajes que no requieren accion bancaria.
- Ejecucion en CPU mediante llama.cpp y Ollama (modo raw).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente bancaria automatizada: el modelo interpreta el mensaje del cliente en dialecto saudí o MSA y decide que herramienta bancaria invocar, lo que permite construir un asistente conversacional que enruta consultas de saldo, transferencias o bloqueos sin intervencion humana en la primera fase.
- Enrutamiento de intenciones en un chatbot bancario: al devolver una decision JSON con la herramienta seleccionada, se integra directamente en un backend que ejecuta la accion correspondiente, reduciendo la necesidad de reglas manuales por idioma y dialecto.
- Validacion de argumentos en transferencias: el modelo puede rechazar valores invalidos (importes, cuentas o formatos) antes de que lleguen al sistema transaccional, actuando como primera capa de validacion semantica.
- Recogida de datos faltantes en flujos de onboarding: cuando el cliente no proporciona todos los campos necesarios, el modelo solicita los valores que faltan en lugar de fallar, lo que mejora la tasa de completado de formularios conversacionales.
- Despliegue en sucursales o entornos con hardware limitado: con Q4_K_M (2,5 GB) o Q8_0 (4,3 GB) puede ejecutarse en portatiles sin GPU mediante Ollama o llama.cpp, adecuado para demos, pruebas de concepto o entornos con restricciones de infraestructura.
- Evaluacion y prototipado de asistentes financieros en arabe: el repositorio incluye codigo de evaluacion, prompt y resultados, lo que sirve como base reproducible para investigar tool calling en dialectos arabes.
- Integracion en pipelines de agentes con confirmacion humana: el autor documenta que el modelo por si solo no es seguro para ejecutar transferencias, por lo que se usa como componente de decision dentro de un sistema que exige confirmacion explicita reconocida por codigo.

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q4_K_M | Modelo sin convertir (4-bit + LoRA, GPU) | Base con prompt fuerte |
|---|---|---|---|---|
| Precision por turno (golden test, 151 turnos) | 90,1% | 89,4% | 92,7% | 59,6% |
| Tamano del archivo | 4,3 GB | 2,5 GB | no disponible | no disponible |

Latencia reportada: mediana de 10,2 s por turno del modelo en un portatil Intel i7-1255U, 16 GB de RAM, sin GPU (`eval/results/latency.json`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5-6 GB para Q8_0 y 3-4 GB para Q4_K_M, segun el tamano de archivo mas el overhead de llama.cpp.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU. Cualquier GPU con al menos 6 GB de VRAM puede ejecutar Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060) para Q8_0; Q4_K_M cabe en GPUs de 4 GB.
- Despliegue: Ollama (via `deploy/Modelfile`) y llama.cpp en modo raw.
- Latencia y throughput: mediana de 10,2 s por turno en CPU (Intel i7-1255U, 16 GB, sin GPU). No se reporta throughput en GPU.
- Requisito critico: el modelo espera el prompt exacto generado por `src/prompting.py` del repositorio (reglas, lista de herramientas e historial de conversacion) y se ejecuta en modo raw.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-arabic-banking-gguf (este) | 4.022.468.096 | no disponible | 90,1% (Q8_0) en golden test propio | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022.468.096 | no disponible | 59,6% con prompt fuerte en el mismo test | Apache 2.0 | Hugging Face |
| qwen3-4b-arabic-banking-lora (adaptador) | 4.022.468.096 | no disponible | 92,7% (4-bit + LoRA, GPU) | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos ajustados de banca en arabe en la informacion proporcionada.

## Limitaciones y advertencias

- Seguridad: el propio autor advierte que el modelo por si solo no es seguro para actuar; bajo inyeccion de prompt sigue emitiendo transferencias. En el sistema completo, toda transferencia requiere confirmacion explicita reconocida por codigo y el banco simulado rechaza transferencias no confirmadas.
- Dependencia del prompt: el modelo requiere el prompt exacto de `src/prompting.py` y modo raw; usarlo con otro formato de prompt puede degradar gravemente el rendimiento (el base baja al 59,6% con un prompt fuerte, y el ajuste esta ligado a ese formato).
- Dominio restringido: disenado solo para enrutamiento de herramientas bancarias en arabe; no es un asistente generalista.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion fuera del golden test de 151 turnos.
- Cobertura limitada de idiomas: solo arabe (saudi y MSA); no se garantiza comportamiento en otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Evaluacion: los resultados provienen de un conjunto de prueba propio del autor (151 turnos), no de benchmarks publicos independientes.
- Licencia: Apache 2.0 permite uso comercial, pero el aviso de seguridad del autor debe tenerse en cuenta en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/aaljuaid97/qwen3-4b-arabic-banking-gguf
- Adaptador LoRA y model card completa: https://huggingface.co/aaljuaid97/qwen3-4b-arabic-banking-lora
- Repositorio GitHub (codigo, evaluacion y demo): https://github.com/aaljuaid97-byte/arabic-banking-assistant
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
