# Kai9987kai/SONAPSE-PICO-STUDIO

## Resumen

SONAPSE-PICO-STUDIO v0.2.0 es un proyecto experimental de TinyML orientado a inferencia offline en el navegador mediante WebAssembly, publicado por el autor Kai9987kai bajo licencia MIT. No es un modelo de lenguaje generativo al uso: su pipeline declarado es de aprendizaje por refuerzo y los artefactos principales son dos ficheros `student.pico` que contienen redes recurrentes GRU-12 cuantizadas a INT4, destiladas a partir de un modelo mayor denominado ASCENT Core28.

El objetivo del proyecto es ejecutar agentes de refuerzo compactos en entornos muy restringidos (navegador con Chromium, runtime C99 fijado) y validar su comportamiento en un entorno GridWorld con contrato de 55 entradas y cuatro logits ordenados arriba, abajo, izquierda y derecha. El paquete incluye el HTML de inferencia offline, el código fuente, tests, ejemplos y los informes de investigación.

Su relevancia actual es limitada pero ilustrativa: muestra un flujo completo de destilación, cuantización INT4 y despliegue TinyML en WebAssembly, con resultados preliminares de validación (15/128 layouts limpios frente a 86/128 del modelo profesor). El propio autor advierte de que los resultados son preliminares, con una sola semilla de entrenamiento y posible solapamiento de layouts, y de que no se ha probado despliegue físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU-12 (red neuronal recurrente, 12 unidades), destilada de ASCENT Core28 |
| Parametros totales | No disponible (el binario extendido ocupa 2.184 bytes en formato PICO v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entorno GridWorld con 55 entradas por paso) |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | No disponible (modelo de control/refuerzo, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PICO v1 (`student.pico`), binarios para runtime C99; no compatible con Transformers AutoModel |

## Arquitectura y entrenamiento

La arquitectura es una GRU de 12 unidades (GRU-12) cuantizada a INT4, destilada a partir de ASCENT Core28. El proyecto denomina a estos artefactos "students" y los distribuye como binarios PICO v1 para un runtime C99 fijado incluido en el ZIP. El repositorio de modelos incluye además PICO-1, ASCENT, AION Nano y dos fixtures sintéticos de runtime; según el manifiesto, Core28 y AION codifican tensores idénticos.

El entrenamiento combina destilación desde el modelo profesor y un pipeline de aprendizaje por refuerzo, con el objetivo de operar en el entorno GridWorld (55 entradas, 4 logits de acción). El ZIP incluye checkpoints de entrenamiento e inputs exactos de replay, lo que permite reproducir la validación. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO, dado que no es un modelo de lenguaje.

## Capacidades

- Control de agente en entorno GridWorld con 55 entradas y 4 acciones discretas (arriba, abajo, izquierda, derecha).
- Inferencia offline en navegador Chromium mediante WebAssembly y el HTML incluido.
- Ejecución en runtime C99 con binarios PICO v1 de tamaño reducido (el estudiante extendido ocupa 2.184 bytes).
- Destilación y cuantización INT4 como parte del flujo de entrenamiento reproducible.
- No soporta generación de texto, tool calling, agentes multi-paso, capacidades multilingües ni visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación educativa en TinyML: permite estudiar de extremo a extremo destilación, cuantización INT4 y despliegue en WebAssembly con un caso reproducible y de tamaño mínimo.
- Benchmarking de robustez ante corrupción de entrada: el propio autor evalúa el modelo con un 5 % de bit flips en el mapa, lo que sirve como banco de pruebas para medir degradación de políticas de refuerzo.
- Demostración de inferencia offline en navegador: el HTML incluido ejecuta el modelo en Chromium sin conexión, útil para talleres y formación en despliegue de modelos ligeros.
- Validación de contratos de interfaz en entornos de control: el contrato GridWorld de 55 entradas y 4 logits actúa como caso de prueba para verificar integración entre runtime C99 y política entrenada.
- Reproducción de experimentos de destilación: el ZIP incluye checkpoints, inputs de replay y SHA256SUMS, lo que facilita auditar resultados y comparar estudiantes frente a Core28.
- Prototipado de políticas de navegación de bajo coste en entornos simulados: como referencia para diseñar agentes compactos, siempre que no se use en navegación crítica para la seguridad.

## Benchmarks y rendimiento

| Modelo | Validacion limpia | Validacion con 5 % bit flips |
|---|---|---|
| Estudiante extendido (2.184 bytes) | 15/128 | 17/128 |
| ASCENT Core28 (profesor) | 86/128 | 14/128 |

Los datos son resultados preliminares de validación emparejada, con una sola semilla de entrenamiento y posible solapamiento de layouts aguas arriba. El estudiante más pequeño perdió rendimiento sustancialmente en condiciones limpias. No se probó despliegue físico.

## Requisitos de hardware

- Inferencia en navegador Chromium mediante WebAssembly, sin requisitos de GPU dedicada.
- El binario del estudiante extendido ocupa 2.184 bytes en formato PICO v1, por lo que el consumo de memoria es mínimo.
- Runtime C99 fijado incluido en el ZIP, ejecutable en CPU.
- No se especifican GPU recomendadas, VRAM estimada, latencia ni throughput.
- No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje ni usa formatos GGUF o safetensors.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SONAPSE-PICO-STUDIO v0.2.0 | GRU-12 INT4 destilada | 2.184 bytes (estudiante extendido) | No disponible | MIT | Hugging Face y GitHub |
| ASCENT Core28 | No disponible | No disponible | No disponible | No disponible (incluida en el ZIP) | Incluido en el paquete |
| AION Nano | No disponible (tensores identicos a Core28) | No disponible | No disponible | No disponible | Incluido en el paquete |
| PICO-1 | No disponible | No disponible | No disponible | No disponible | Incluido en el paquete |

No se dispone de modelos externos comparables en la información proporcionada; las alternativas listadas son artefactos del mismo proyecto.

## Limitaciones y advertencias

- Resultados preliminares con una sola semilla de entrenamiento y posible solapamiento de layouts aguas arriba.
- El estudiante extendido pierde rendimiento sustancial en validación limpia (15/128 frente a 86/128 del profesor).
- El estudiante más pequeño también perdió rendimiento sustancial; no se recomienda su uso fuera de experimentación.
- No es apto para navegación crítica para la seguridad.
- No es compatible con Transformers AutoModel; requiere el runtime C99 y el contrato GridWorld de 55 entradas y 4 logits.
- No se ha probado despliegue físico.
- Licencia MIT, por lo que el uso comercial está permitido, pero las licencias y avisos de terceros (Kai Piper, contribuidores de ASCENT, AI Village y otros) deben revisarse en el ZIP.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-PICO-STUDIO
- Repositorio GitHub (release citada): https://github.com/kai9987kai/SONAPSE-PICO-STUDIO/tree/c22f39a0c654d99e73a62ca05fff32f291c7e832
