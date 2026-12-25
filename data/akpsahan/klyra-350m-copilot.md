# akpsahan/Klyra-350M-Copilot

## Resumen

Klyra-350M-Copilot es un modelo de generacion de codigo de 350M de parametros (354.483.968 exactos) desarrollado por Polyvor Labs, construido mediante ajuste fino del modelo base LiquidAI/LFM2.5-350M-Base. Esta disenado especificamente para flujos de trabajo locales en editores: completado inline, fill-in-the-middle (FIM), sintesis de funciones cortas y correccion de errores pequenos. Su entrenamiento se centro principalmente en Python, con JavaScript y TypeScript incluidos en la mezcla.

El modelo resuelve el problema de disponer de asistencia de codigo con latencia muy baja y requisitos de hardware minimos, sin depender de APIs externas ni de conexion a internet. Con apenas 709 MB en FP16, es adecuado para ejecutarse en portatiles y maquinas sin GPU dedicada, lo que lo hace relevante para equipos que priorizan privacidad del codigo y despliegue local. Se distribuye en formato safetensors fusionado y no requiere plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM2, segun tag del Hub); detalles internos no disponibles |
| Parametros totales | 354.483.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; pesos en FP16 como referencia |
| Idiomas soportados | Ingles (en) |
| Licencia | other (hereda LFM1.0 del modelo base) |
| Formato de pesos | safetensors (modelo fusionado, sin plantilla de chat) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M-Base y se ha entrenado con preentrenamiento continuo (CPT) y ajuste fino supervisado (SFT) mediante LoRA en BF16 con rango 64 y alpha 128. Los datos provienen de conjuntos publicos filtrados de codigo (NVIDIA OpenCodeInstruct y OpenCodeGeneticInstruct) junto con ejercicios generados localmente. Los objetivos de entrenamiento y las comprobaciones de desarrollo se verificaron en un sandbox de Python Wasmtime/WASI con limite de 128 MiB de memoria y sin acceso a red ni al sistema de archivos del host; los checkpoints se seleccionaron mediante una particion interna de desarrollo, descartando candidatos de CPT que regresaban en pruebas funcionales.

El modelo implementa fill-in-the-middle mediante marcadores en texto plano codificados por el tokenizador base, sin anadir IDs de token especiales nuevos: `<<<KLYRA_FIM_PREFIX>>>`, `<<<KLYRA_FIM_SUFFIX>>>` y `<<<KLYRA_FIM_MIDDLE>>>`. No se ha realizado RLHF; el autor indica que no se evaluo comportamiento de rechazo ni seguridad.

## Capacidades

- Generacion de texto y codigo en Python, JavaScript y TypeScript.
- Completado inline de codigo en editores.
- Fill-in-the-middle (FIM) con marcadores en texto plano.
- Sintesis de funciones cortas y correccion de errores acotados.
- Inferencia local sin dependencias de red; pesos fusionados sin plantilla de chat.
- No soporta tool calling, function calling ni comportamiento de agente autonomo (fuera del uso previsto).
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado en editores locales: el modelo genera continuaciones de 128 tokens en modo greedy con baja latencia gracias a sus 350M de parametros, integrándose en extensiones tipo VS Code o Neovim sin salida a la nube.
- Fill-in-the-middle en refactorizacion: uso de los marcadores KLYRA_FIM para rellenar el cuerpo de funciones entre prefijo y sufijo, util en tareas de relleno acotado dentro del editor.
- Generacion de funciones auxiliares cortas: escribir utilidades como validadores, parsers o helpers matematicos con revision humana posterior.
- Sugerencias de correccion de errores sintacticos: el autor reporta un 84% de coincidencia exacta en su conjunto interno de reparacion de errores, adecuado para borradores que el desarrollador revisa.
- Entornos con restricciones de privacidad: al ejecutarse completamente en local con 709 MB en FP16, encaja en portatiles para equipos que no pueden enviar codigo a servicios externos.
- Prototipado educativo: asistencia basica de codigo en aulas o laboratorios sin GPU, aprovechando su reducido consumo de memoria.

## Benchmarks y rendimiento

Evaluacion local greedy con EvalPlus (HumanEvalPlus v0.1.10, MbppPlus v0.2.0, EvalPlus v0.3.1, 512 tokens maximos generados):

| Benchmark | Tareas | Pass@1 |
|---|---:|---:|
| HumanEval | 164 | 17,7% |
| HumanEval+ | 164 | 16,5% |
| MBPP | 378 | 32,5% |
| MBPP+ | 378 | 25,1% |
| Media (HumanEval y MBPP) | — | 25,10% |
| Media (los cuatro) | — | 22,95% |

Metricas adicionales reportadas por el autor:

- Validez sintactica publica: 97,42% (528 de 542 generaciones).
- Conjunto interno de 600 ejemplos y 12 modos: 98,0% de validez sintactica en tareas de codigo, 84% de coincidencia exacta en reparacion de errores, 36% en completado inline y 10% en FIM.
- Comparativa de familia sub-400M en 2026: puesto 4 de 8 por media de Pass@1 en HumanEval y MBPP, recopilada de informes publicados sin reejecutar los modelos externos con el mismo script.

## Requisitos de hardware

- VRAM estimada para inferencia: ~700 MB en FP16 (pesos de 709 MB); en cuantizacion de 8 bits rondaria los 400 MB y en 4 bits en torno a 250 MB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; funciona tambien en CPU.
- Cabe en GPU consumer sin problemas, incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: transformers (confirmado en la model card, con `torch.float16` y `device_map="auto"`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

El autor referencia una comparativa de familia sub-400M con 8 modelos, pero no se detallan los nombres ni sus metricas en la informacion disponible.

| Modelo | Parametros | Contexto | Pass@1 HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-Copilot | 354M | No disponible | 17,7% | other (LFM1.0) | Hugging Face |
| LiquidAI/LFM2.5-350M-Base | ~350M | No disponible | No disponible | LFM1.0 | Hugging Face |
| Alternativas sub-400M (familia 2026) | <400M | No disponible | Ranking 4/8 en media HumanEval+MBPP | No disponible | No disponible |

## Limitaciones y advertencias

- No esta probado ni pensado como agente autonomo de programacion, escaner de vulnerabilidades ni chatbot de proposito general.
- La validez sintactica no garantiza correccion funcional; el desarrollador debe ejecutar siempre pruebas unitarias y analisis estatico sobre el codigo generado.
- No se ha evaluado en RLHF de seguridad, comportamiento de rechazo, inyeccion de prompts indirecta ni benchmarks como CWE-Bench o SWE-bench.
- El rendimiento en FIM es bajo en el conjunto interno (10% de coincidencia exacta); usarlo como sugerencia borrador, no como salida definitiva.
- La licencia "other" del autor hereda la LFM1.0 del modelo base; verificar los terminos de la licencia upstream y los requisitos de atribucion (datasets CC BY 4.0 de NVIDIA) antes de uso comercial o redistribucion.
- La evaluacion comparativa con la familia sub-400M proviene de informes publicados sin reevaluacion homogenea, por lo que los numeros no son estrictamente comparables.
- El autor no detalla la longitud de contexto soportada ni cuantizaciones oficiales; en produccion habria que validar ambos extremos.
- Sesgos: no documentados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/akpsahan/Klyra-350M-Copilot
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Web de Polyvor Labs: https://polyvorlabs.com
- Dataset NVIDIA OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset NVIDIA OpenCodeGeneticInstruct: https://huggingface.co/datasets/nvidia/OpenCodeGeneticInstruct
- EvalPlus: https://github.com/evalplus/evalplus
- Referencia duplicada en la model card (mismo modelo, autor): https://huggingface.co/Jahirrrr/Klyra-350M-Copilot
