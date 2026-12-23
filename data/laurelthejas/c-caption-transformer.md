# laurelthejas/c-caption-transformer

## Resumen

C-Caption Transformer es un modelo de lenguaje decoder-only entrenado desde cero por el autor laurelthejas, especializado en generar programas en C a partir de descripciones en ingles, explicar codigo C y responder preguntas sobre el lenguaje. No es un modelo de proposito general: es un proyecto educativo y de investigacion que cubre mas de 470 tipos de tareas dentro del dominio de C, con tres versiones de distinto tamano (11,1 M, 20,3 M y 99,2 M de parametros) y licencia MIT.

La version recomendada, la v3, emplea tokenizacion por subpalabras con un vocabulario de 8.192 tokens, ventana de 2.048 subpalabras, 12 capas, 12 cabezas de atencion y anchura 768. Se entreno en dos GPU T4 de Kaggle durante 52.000 pasos sobre aproximadamente 577.000 programas y 118.076 pares de preguntas y respuestas. Su relevancia practica reside en que el modelo completo, desde los datos hasta la aplicacion, es reproducible y ejecutable en un portatil, lo que lo convierte en una referencia util para estudiar el ciclo completo de entrenamiento e inferencia de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, entrenado desde cero |
| Parametros totales | 99,2 M (v3); 20,3 M (v2); 11,1 M (v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 subpalabras (v3 y v2); 1.024 caracteres (v1) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (acompanado de config.json, SHA256SUMS.txt y, en v3, tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura clasica: la v3 tiene 12 capas, 12 cabezas de atencion y una anchura de 768, con tokenizacion por subpalabras de 8.192 tokens. Las versiones v1 y v2 operan a nivel de caracter con un vocabulario de 92 simbolos, con 6 capas / 6 cabezas / anchura 384 y 8 capas / 7 cabezas / anchura 448 respectivamente. No se indica en la informacion disponible el uso de tecnicas como RLHF, DPO, decodificacion especulativa o atencion lineal.

El entrenamiento se realizo integramente en GPU gratuitas: v1 (8.000 pasos) y v2 (24.000 pasos) en una T4 de Google Colab, y v3 (52.000 pasos) en dos T4 de Kaggle. Los datos provienen del dataset propio laurelthejas/c-caption-dataset: la v3 se entreno con unos 577.000 programas repartidos en mas de 470 tipos de tareas y 118.076 pares de preguntas y respuestas. La perdida de validacion reportada es de 0,107 por subpalabra en v3, 0,054 por caracter en v1 y 0,042 por caracter en v2; el autor advierte que la perdida de v3 no es comparable con las anteriores por la diferencia de unidad de tokenizacion.

## Capacidades

- Generacion de programas en C a partir de una caption en ingles, incluyendo un plan previo, el codigo y una explicacion.
- Composicion de programas que combinan varias habilidades (ordenacion, grafos, graficos).
- Cobertura de dominios: estadistica, metodos numericos, algebra lineal, transformadas, procesado de imagen, vision por computador, procesado de lenguaje, deep learning, IA generativa y agentica, aprendizaje por refuerzo, logica difusa, dispositivos embebidos y robotica.
- Explicacion de codigo C siguiendo los valores paso a paso.
- Respuesta a preguntas sobre C y temas relacionados.
- Reparacion de errores de compilacion a partir unicamente del codigo.
- Reconocimiento de temas fuera de su dominio de entrenamiento (65 de 80 casos identificados correctamente).
- Protocolo de texto con marcadores (`/* Caption: ... */`, `/* Question: ... */`, `/* Explanation:`, `/* Error:`) y terminacion con `// END`.
- No se reporta soporte de tool calling, function calling, agentes multi-paso ni capacidades multimodales.

## Casos de uso

- Generacion de programas C educativos: a partir de una caption como "Reverse a string in place" el modelo produce plan, codigo y explicacion; es adecuado para materiales docentes y ejercicios de programacion.
- Reparacion automatica de errores de compilacion: dado un programa que no compila, el modelo genera una version corregida (67 de 100 aciertos en las pruebas del autor), util en pipelines de formacion o prototipado.
- Explicacion de codigo existente: el modelo recorre los valores paso a paso; con ejecucion del programa la tasa de explicaciones correctas sube al 73 %, frente al 43 % sin ejecucion.
- Asistente de preguntas sobre C: responde consultas sobre funciones de libreria (por ejemplo, `malloc`) con 30 de 30 aciertos en las formulaciones del dataset, aunque solo el 27 % en formulaciones nuevas.
- Prototipado rapido en dominios cientificos: cubre estadistica, algebra lineal, procesado de imagen o robotica embebida, lo que permite generar esqueletos de codigo en un portatil sin GPU dedicada.
- Deteccion de peticiones fuera de dominio: el modelo avisa cuando un tema queda fuera de su entrenamiento, lo que permite usarlo como filtro previo en un sistema mayor.
- Experimentacion docente con LLM: al estar todo abierto (datos, tokenizador, entrenamiento, tests y aplicacion), sirve para ensenar el ciclo completo de entrenamiento de un transformer decoder-only.

## Benchmarks y rendimiento

Resultados de la version 3 publicados en la model card. Cada programa se compilo y ejecuto, y se considera correcto solo si la salida impresa coincide exactamente con la esperada; la evaluacion cubre 951 peticiones de test.

| Test | Resultado |
|---|---|
| Peticiones similares a los datos de entrenamiento | 80 % a la primera, 88 % cuando responde |
| Peticiones excluidas del entrenamiento, temas anteriores | 70 % a la primera, 84 % cuando responde |
| Peticiones excluidas del entrenamiento, 14 areas mas recientes | 81 % a la primera, 87 % cuando responde |
| Programas que combinan varias habilidades | 76 % a la primera, 91 % cuando responde |
| Programas con error de compilacion reparados solo con el codigo | 67 de 100 |
| Explicaciones de programas combinados, con ejecucion | 73 % con todos los resultados correctos |
| Explicaciones solo a partir del codigo | 43 % con todos los resultados correctos |
| Preguntas sobre C | 30 de 30 en las formulaciones del dataset; 27 % en formulaciones nuevas |
| Temas fuera del entrenamiento reconocidos como tales | 65 de 80 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 99,2 M de parametros en v3, los pesos en safetensors ocupan del orden de cientos de MB y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor entreno en T4 (Colab y Kaggle); la inferencia puede ejecutarse en CPU (`CCaptionModel(..., "cpu")`) o en CUDA.
- Cabe en GPU consumer: si, en cualquier GPU con unos pocos GB de VRAM; el modelo esta disenado para ejecutarse en un portatil.
- Opciones de despliegue: libreria Python propia del proyecto (`c_caption_model.CCaptionModel`) con pesos safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de generacion de codigo C entrenados desde cero con este perfil (menos de 100 M de parametros, licencia MIT y dominio acotado). Como referencia de categoria, se situa en la gama de modelos pequenos tipo GPT-2 (124 M de parametros, contexto 1.024 tokens, licencia MIT), pero con especializacion en C y tokenizacion por subpalabras de 8.192 tokens en la v3.

| Modelo | Parametros | Contexto | Dominio | Licencia |
|---|---|---|---|---|
| C-Caption Transformer v3 | 99,2 M | 2.048 subpalabras | Generacion y explicacion de C | MIT |
| C-Caption Transformer v2 | 20,3 M | 2.048 caracteres | Generacion y explicacion de C | MIT |
| C-Caption Transformer v1 | 11,1 M | 1.024 caracteres | Generacion y explicacion de C | MIT |

## Limitaciones y advertencias

- El modelo rinde bien solo en sus temas de entrenamiento (mas de 470 tipos de tareas); ante tareas nuevas puede generar el programa mas parecido que conozca.
- Un programa puede compilar y aun asi producir una salida distinta de la solicitada; la verificacion fiable requiere ejecutarlo, como hace la aplicacion del proyecto.
- Los numeros en las explicaciones son mas fiables cuando el programa se ejecuta; sin ejecucion, solo el 43 % de las explicaciones son completamente correctas.
- El rendimiento en preguntas sobre C cae del 30 de 30 (formulaciones del dataset) al 27 % en formulaciones nuevas, lo que indica una generalizacion linguistica limitada.
- Solo soporta ingles.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantias ni soporte.
- Proyecto de autor individual, con 124 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- No se documentan sesgos especificos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/laurelthejas/c-caption-transformer
- Dataset: https://huggingface.co/datasets/laurelthejas/c-caption-dataset
- GitHub (codigo, notebooks, generadores del dataset y aplicacion): https://github.com/laurelthejas/c-caption-transformer
- Comparativa de versiones: https://github.com/laurelthejas/c-caption-transformer/blob/main/VERSIONS.md
