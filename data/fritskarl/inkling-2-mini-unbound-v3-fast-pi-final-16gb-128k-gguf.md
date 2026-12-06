# fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF

## Resumen

Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF es una cuantización GGUF publicada por el usuario fritskarl, pensada para ejecutar un agente de programación (pi) sobre una GPU de consumo de 16 GB con una ventana de contexto de 128K. No es un modelo entrenado desde cero, sino una compilación de pesos derivada de varios checkpoints encadenados: la base thinkingmachines/Inkling-2-Mini, la variante sin restricciones nokeepai/Inkling-2-Mini-Unbound, el adaptador de agente harness-hub/Inkling-2-Mini-pi-adapted, el drafter incoai/Inkling-2-Mini-DFlash2 y el empaquetado Lucebox/LuceLoop-26B-Fast-GGUF. El autor aplica una cuantización por capas (Q3mix, 10,3 GiB) en lugar de un IQ3_M uniforme, liberando 1,7 GiB que permiten alojar el drafter de decodificación especulativa junto al modelo y el contexto completo en VRAM.

El resultado es un artefacto orientado a un caso de uso muy concreto: agentes autónomos de código que necesitan contexto largo, llamadas a herramientas y velocidad por turno. Según la model card, el conjunto completo ocupa 14,5 GB en una RTX 5060 Ti de 16 GB con contexto de 128K y drafter activo, y alcanza 2,3-2,5 s por turno en PolyStrata frente a 3,3-3,5 s en llama.cpp. El modelo está marcado como uncensored (sin rechazos) y su licencia es Apache 2.0.

La relevancia actual reside en la técnica de empaquetado: demuestra cómo ajustar cuantización selectiva, decodificación especulativa y caché de prompt para que un modelo de decenas de miles de millones de parámetros con contexto de 128K funcione en una sola tarjeta consumer, algo que con cuantizaciones uniformes deja sin espacio al drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (tag `inkling2_loop`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 494.491.136 (dato safetensors del repo); el nombre comercial "26B" aparece en el modelo base LuceLoop-26B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q3mix (mapa por capas, 10,3 GiB); drafter en Q8_0 (0,5 GiB); existe una variante IQ3_M (12,0 GiB) del mismo checkpoint |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); drafter safetensors convertido a GGUF Q8_0 |

## Arquitectura y entrenamiento

El checkpoint subyacente pertenece a la familia Inkling-2-Mini, etiquetada como MoE y con un esquema de bucle (`inkling2_loop`) que el motor PolyStrata implementa de forma nativa para GGUFs de este tipo. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card solo indica la cadena de modelos base y que el adaptador `pi` proviene de harness-hub.

La innovación técnica de esta publicación no está en el entrenamiento sino en el empaquetado: una cuantización por tensor (`quant-map.txt` para `llama-quantize --tensor-type-file`) que reduce el tamaño a 10,3 GiB manteniendo calidad "casi idéntica" al IQ3_M según el autor, y la integración de un drafter de decodificación especulativa (DFlash 2 de incoai, Apache 2.0) convertido con el conversor de llama.cpp y cuantizado a Q8_0. El conjunto se acompaña de `pi-warm-compact`, una herramienta que elimina la pausa de compactación de conversación (de 48-93 s a 0 s).

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 128K tokens.
- Agente de programación autónomo: escritura de docstrings, tests y edición de módulos Python en tareas de múltiples pasos.
- Soporte de tool calling / function calling (integrado en el harness `pi`).
- Razonamiento multi-paso con modo de pensamiento configurable (`thinking high` en las pruebas del autor).
- Decodificación especulativa mediante drafter DFlash 2 para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: no soportada (la configuración de PolyStrata indica `--vision no`; la model card especifica "Text only").
- Modo uncensored: elimina los rechazos del modelo base y sigue instrucciones dañinas.

## Casos de uso

- Agente de código en producción: integrado en el harness `pi` o similar, el modelo escribe docstrings y tests para decenas de módulos Python, ejecuta herramientas y mantiene 8 de 8 hechos plantados a través de la compactación de contexto, gracias a la ventana de 128K y a `pi-warm-compact`.
- Asistente de refactorización sobre repositorios grandes: la ventana de 128K permite cargar varios ficheros y el historial de cambios en una sola sesión, evitando trocear el contexto y perder coherencia entre módulos.
- Automatización de CI/CD con tool calling: el modelo puede invocar comandos, leer resultados de tests y corregir fallos en bucle, integrándose en pipelines que requieran un agente que actúe sobre el sistema de ficheros.
- Despliegue en estación de trabajo con GPU consumer: una RTX 5060 Ti de 16 GB ejecuta el modelo completo con contexto de 128K y drafter en 14,5 GB, lo que permite tener un agente local sin depender de APIs externas.
- Generación de pruebas unitarias a escala: sobre un conjunto de módulos, el modelo produce tests ejecutables y verifica que pasan, reduciendo el trabajo manual de cobertura.
- Investigación sobre cuantización selectiva: el mapa por capas y los datos de s/turno sirven como referencia para estudiar el equilibrio entre tamaño, calidad y velocidad en GPUs de gama media.
- Escenarios que requieren baja latencia por turno: con 2,3-2,5 s por turno en PolyStrata, es adecuado para agentes interactivos donde el usuario espera respuestas en segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta métricas propias de la tarea `pi-warm-compact` (docstrings y tests para 80 módulos Python, thinking high, 128K), medidas en una RTX 5060 Ti 16 GB:

| Configuracion | s/turno | Pausa en compactacion | Primer turno tras compactar | Duracion total (turnos) | VRAM usada |
|---|---:|---:|---:|---|---|
| Este fichero en PolyStrata, con pi-warm-compact | 2,48 / 2,26 / 2,40 | 0 s | 12 / 17 / 13 s | 436 s (176) / 737 s (326) / 423 s (177) | 14,5 GB |
| Este fichero en PolyStrata, sin pi-warm-compact | 2,37 / 2,85 | 48 / 51 s | 20 / 20 s | 773 s (327) / 704 s (247) | 14,5 GB |
| Este fichero en llama.cpp + DFlash 2, con pi-warm-compact | 3,40 / 3,45 / 3,32 | 0 s | 11 / 7 / 7 s | 1.150 s (338) / 871 s (253) / 1.062 s (320) | 15,4 GB |
| IQ3_M en llama.cpp, sin drafter, con pi-warm-compact | 5,31 | 0 s | 15 s | 1.308 s (247) | 15,7 GB |
| IQ3_M en llama.cpp, sin drafter ni pi-warm-compact | 5,30 | 93 s | 35 s | 877 s (166) | 15,7 GB |

Todas las ejecuciones superaron los tests y conservaron 8 de 8 hechos plantados tras la compactación. En Mac, la build oQ4e del mismo checkpoint logra 2,45-2,98 s/turno en M3 Max con oMLX + Splash, frente a 5,6-6,1 del IQ3_M en PolyStrata Metal beta.

## Requisitos de hardware

- VRAM: 14,5 GB con modelo + contexto 128K + drafter en PolyStrata; 15,4 GB en llama.cpp con drafter. El IQ3_M sin drafter ocupa 15,7 GB.
- GPU probada: NVIDIA RTX 5060 Ti 16 GB (Linux). PolyStrata aprovecha tensor cores FP4 en tarjetas RTX 50.
- Cabe en GPU consumer de 16 GB; no hay datos para tarjetas de 8 o 12 GB, que previsiblemente no admitirían el contexto completo con drafter.
- Despliegue recomendado: PolyStrata 0.2.20-poly.8 o superior (motor propio para GGUFs `inkling2_loop`, una petición a la vez, descarga su propio drafter). Alternativa: llama.cpp b12898 o superior con el drafter Q8_0 adjunto.
- En Mac: usar la build oQ4e con oMLX + Splash; no hay datos de este Q3mix en Apple Silicon.
- Latencia: 2,3-2,5 s/turno en PolyStrata y 3,3-3,5 s/turno en llama.cpp sobre RTX 5060 Ti. Throughput en tokens/s no disponible.
- Windows: el instalador `START-HERE.bat` acepta las mismas opciones, pero el autor solo lo probó en Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este fichero (Q3mix) | 494 M (safetensors declarado) | 128K | Apache 2.0 | GGUF | Cuantización por capas + drafter; 2,3-2,5 s/turno en PolyStrata |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final IQ3_M | mismo checkpoint | 128K | Apache 2.0 | GGUF | 12,0 GiB; sin espacio para drafter en 16 GB; 5,3 s/turno en llama.cpp |
| Inkling-2-Mini-Unbound-v3-Fast-pi-final oQ4e | mismo checkpoint | 128K | Apache 2.0 | MLX | Orientado a Mac; 2,45-2,98 s/turno en M3 Max |
| Inkling-2-Mini (base, thinkingmachines) | no disponible | no disponible | no disponible | no disponible | Modelo original sin adaptador `pi` ni uncensoring |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modelo uncensored: Unbound elimina los rechazos y sigue instrucciones dañinas; el usuario es responsable del uso y del filtrado necesario en su aplicación.
- Pruebas limitadas: una sola máquina, diez ejecuciones de agente a 128K (cinco en PolyStrata, tres en llama.cpp con este fichero, dos con IQ3_M en llama.cpp) y las mediciones de cuantización; el checkpoint se probó más en la build oQ4e MLX.
- Discrepancia de tamaño: el dato safetensors declara 494 millones de parámetros, mientras el nombre del modelo base menciona 26B; no se aclara en la información disponible y conviene verificar antes de dimensionar infraestructura.
- Solo texto: sin visión ni audio.
- Idiomas soportados no documentados; no se garantiza calidad fuera del inglés.
- PolyStrata es experimental para Inkling y sirve una petición a la vez, lo que limita el despliegue multiusuario.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación específica publicada.
- Dependencia de versiones concretas (PolyStrata 0.2.20-poly.8, llama.cpp b12898, pi 1.7.0); cambios de versión pueden alterar el rendimiento medido.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los adaptadores pueden tener condiciones adicionales no detalladas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Variante IQ3_M: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Variante oQ4e (MLX, Mac): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Drafter DFlash 2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo base sin restricciones: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador pi: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Empaquetado LuceLoop: https://huggingface.co/Lucebox/LuceLoop-26B-Fast-GGUF
- Motor PolyStrata: https://github.com/simplexai-labs/PolyStrata
- Agente pi: https://github.com/earendil-works/pi
- Benchmark pi-warm-compact: https://github.com/fritskarl/pi-warm-compact
