# Jahirrrr/Klyra-350M-Copilot

## Resumen

Klyra-350M-Copilot es un modelo de lenguaje especializado en completado de codigo desarrollado por Polyvor Labs. Se construye sobre el modelo base LiquidAI/LFM2.5-350M-Base mediante un proceso de preentrenamiento continuado (CPT) y ajuste fino supervisado (SFT) con LoRA en BF16. Con 354.483.968 parametros, esta disenado especificamente para flujos de trabajo en editores locales: completado en linea, fill-in-the-middle (FIM), sintesis de funciones cortas y correccion de errores puntuales.

El modelo se enfoca principalmente en Python, aunque incluye JavaScript y TypeScript en su mezcla de entrenamiento. Su principal atractivo es el tamano reducido (aproximadamente 709 MB en FP16), que permite ejecucion local en hardware modesto, algo relevante para herramientas de asistencia de codigo que requieren baja latencia y privacidad de datos. No requiere plantilla de chat y se distribuye como Safetensors fusionado.

La relevancia actual de este modelo radica en la tendencia hacia modelos pequenos especializados que pueden desplegarse en el propio entorno del desarrollador, evitando dependencias de API externas. Su licencia es "other" (hereda las condiciones de LFM1.0 del modelo base), lo que exige revisar los terminos upstream antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM2.5, no se detalla la variante exacta) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en); codigo en Python, JavaScript y TypeScript |
| Licencia | other (basada en LFM1.0 del modelo base) |
| Formato de pesos | Safetensors (fusionado, sin plantilla de chat) |

## Arquitectura y entrenamiento

Klyra-350M-Copilot parte de LiquidAI/LFM2.5-350M-Base, un transformer de 350M parametros. El autor no detalla innovaciones arquitectonicas propias mas alla de la herencia del modelo base. El entrenamiento consistio en preentrenamiento continuado (CPT) seguido de ajuste fino supervisado (SFT) mediante LoRA en BF16 con rango 64 y alpha 128.

Los datos de entrenamiento provienen de conjuntos publicos filtrados de codigo: OpenCodeInstruct y OpenCodeGeneticInstruct (ambos de NVIDIA, bajo CC BY 4.0), complementados con ejercicios generados localmente. Los objetivos de entrenamiento y las comprobaciones de desarrollo se verificaron dentro de un sandbox Wasmtime/WASI para Python con limite de 128 MiB de memoria y sin acceso a red ni al sistema de archivos del host. Los checkpoints se seleccionaron mediante un split de desarrollo interno, descartando aquellos candidatos de CPT que degradaban las comprobaciones funcionales.

El modelo utiliza marcadores de FIM en texto plano codificados por el tokenizador base (sin tokens especiales adicionales): `<<<KLYRA_FIM_PREFIX>>>`, `<<<KLYRA_FIM_SUFFIX>>>` y `<<<KLYRA_FIM_MIDDLE>>>`.

## Capacidades

- Generacion de codigo en Python (foco principal), JavaScript y TypeScript.
- Completado en linea (inline completion) para editores de codigo.
- Fill-in-the-middle (FIM) mediante marcadores de texto plano.
- Sintesis de funciones cortas.
- Correccion de errores puntuales (bug repair), con un 84% de coincidencia exacta en el conjunto interno de 600 ejemplos.
- Generacion de texto general (pipeline text-generation), aunque no es su proposito principal.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles para texto; el codigo cubre tres lenguajes.
- No se documentan modos especiales como thinking, vision o audio.

## Casos de uso

- Completado en linea en editores: el modelo puede integrarse en extensiones de VS Code o similares para sugerir continuaciones de codigo mientras el desarrollador escribe, aprovechando su bajo requisito de recursos y su capacidad de generar hasta 128 tokens nuevos con decodificacion greedy.
- Fill-in-the-middle en refactorizacion: usando los marcadores FIM, el modelo puede rellenar huecos en funciones existentes, util para completar cuerpos de funciones o insertar logica entre un prefijo y un sufijo dados.
- Sintesis de funciones cortas: adecuado para generar utilidades pequenas (por ejemplo, funciones de validacion, conversion o formateo) que el desarrollador revisa y prueba antes de integrar.
- Correccion de errores puntuales: con un 84% de coincidencia exacta en tareas de reparacion de bugs del conjunto interno, puede proponer parches acotados que el desarrollador valida con tests.
- Asistencia local con privacidad: al ejecutarse en el propio equipo (709 MB en FP16), permite completado de codigo sin enviar fragmentos de codigo propietario a servicios externos.
- Prototipado rapido en Python: util para generar esqueletos de funciones y pequenas rutinas durante sesiones exploratorias, con validacion posterior mediante tests unitarios.
- Educacion y aprendizaje: puede servir como ejemplo de modelo pequeno especializado para quienes estudian tecnicas de CPT y SFT con LoRA sobre modelos base de 350M.

## Benchmarks y rendimiento

Evaluacion local con decodificacion greedy mediante EvalPlus (HumanEvalPlus v0.1.10, MbppPlus v0.2.0, EvalPlus v0.3.1, 512 tokens nuevos maximo):

| Benchmark | Tareas | Pass@1 |
|---|---:|---:|
| HumanEval | 164 | 17,7% |
| HumanEval+ | 164 | 16,5% |
| MBPP | 378 | 32,5% |
| MBPP+ | 378 | 25,1% |
| Media (HumanEval y MBPP) | — | 25,10% |
| Media (los cuatro) | — | 22,95% |

- Validez sintactica publica: 97,42% (528 de 542 generaciones).
- Conjunto interno retenido (600 ejemplos, 12 modos): 98,0% de validez sintactica en tareas de codigo, 84% de coincidencia exacta en reparacion de bugs, 36% en completado en linea y 10% en FIM.
- Comparativa de la familia sub-400M de 2026: puesto 4 de 8 por media de Pass@1 en HumanEval y MBPP. Esta comparativa se compilo a partir de informes publicados y los modelos externos no se reejecutaron con el mismo script de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en FP16; menos de 0,5 GB con cuantizacion a 8 bits o inferior (estimacion a partir del tamano de pesos, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores ofrecen margen amplio. Tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers (segun la model card); al ser un modelo estandar de la libreria transformers con pesos Safetensors, es compatible con frameworks de inferencia habituales como llama.cpp, Ollama o vLLM, aunque el autor no documenta configuraciones especificas para ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos detallados de modelos comparables en la informacion proporcionada. La model card menciona una comparativa de la familia sub-400M de 2026 (puesto 4 de 8 por media de Pass@1 en HumanEval y MBPP), pero no se enumeran los modelos concretos ni sus cifras.

| Modelo | Parametros | Contexto | Pass@1 HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klyra-350M-Copilot | 354M | no disponible | 17,7% | other (LFM1.0) | Hugging Face |
| Alternativas sub-400M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No esta probado ni disenado como agente de codigo autonomo, escaner de vulnerabilidades ni chatbot de proposito general.
- La validez sintactica no garantiza correccion funcional: es imprescindible ejecutar tests unitarios y comprobaciones estaticas sobre el codigo generado.
- No se ha evaluado en seguridad RLHF, comportamiento de rechazo, inyeccion de prompts indirecta ni benchmarks de seguridad (CWE-Bench, SWE-bench).
- El rendimiento en FIM es bajo (10% en el conjunto interno), por lo que su uso en infilling debe tratarse con cautela.
- El soporte de idiomas se limita al ingles para texto; no se documenta cobertura multilingue.
- La licencia "other" hereda los terminos de LFM1.0 del modelo base; es necesario revisar las condiciones upstream y los requisitos de atribucion de los datasets (CC BY 4.0) antes de uso comercial o redistribucion.
- El modelo puede generar codigo inseguro o incorrecto; tratar la salida como texto no confiable y aislar su ejecucion en herramientas downstream.
- No hay datos publicados sobre sesgos especificos ni sobre el comportamiento en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-Copilot
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M-Base
- Web del desarrollador: https://polyvorlabs.com
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset OpenCodeGeneticInstruct: https://huggingface.co/datasets/nvidia/OpenCodeGeneticInstruct
- EvalPlus: https://github.com/evalplus/evalplus
- Imagen de benchmarks: https://i.ibb.co.com/mr9MR03M/Code-Generated-Image-2.png
