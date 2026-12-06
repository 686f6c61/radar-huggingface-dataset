# Maximilian228/Geode-Qwen3.8-Flash-Next

## Resumen

Geode-Qwen3.8-Flash-Next es un empaquetado de cuantización del modelo Qwen3.8-Flash-Next, desarrollado por el equipo Qwen, preparado por Maximilian228 para su uso en Geode, una aplicación Android que ejecuta modelos de lenguaje íntegramente en el teléfono sin conexión a la nube ni cuentas de usuario. Se trata de una mezcla de expertos (MoE) de 180 000 millones de parámetros totales, de los cuales se activan 10 de sus 512 expertos por token, con 48 capas que combinan Gated DeltaNet y atención con indexador disperso, cuatro flujos de hiperconexión y una tabla de embeddings de n-gramas de 51 000 millones de parámetros que se lee por filas.

El pack está cuantizado a 4 bits con GPTQ directamente desde el checkpoint BF16 de Qwen, con escalas FP8 por cada 16 valores y una escala adicional por matriz (formato q4i propio de Geode). El objetivo es hacer viable en un teléfono de gama alta un modelo que en BF16 ocuparía cientos de gigabytes, leyendo desde almacenamiento flash solo las filas de la tabla de n-gramas y los diez expertos por capa que cada token necesita.

Es relevante porque demuestra que la inferencia de un MoE de escala 180B es posible en hardware móvil con presupuesto de memoria de 10 GB, a costa de velocidades de decodificación muy bajas (unos 3 tokens/s en un Snapdragon 8 Elite). El pack no es GGUF y no carga en otros runtimes: usa el formato propio de Geode descrito por `geode.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 48 capas (Gated DeltaNet y atención con indexador disperso), cuatro flujos de hiperconexión, 512 expertos con 10 activos por token, tabla de embeddings de n-gramas |
| Parametros totales | 180 000 millones (según model card); 66 560 millones reportados en safetensors del repo |
| Parametros activos | 10 de 512 expertos por token (número total de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4i de Geode (4 bits con escala FP8 por cada 16 y escala por matriz, GPTQ desde BF16); lm_head y embeddings a 8 bits; routers, hiperconexiones, indexador y proyecciones de n-gramas en bf16; tabla de n-gramas en FP8 (51,2 GB) o q4 (28,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como `other` / `qwen-community-1.0`) |
| Formato de pesos | Formato propio de Geode (`geode.json`); no es GGUF ni carga en otros runtimes |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos de 48 capas que alterna capas Gated DeltaNet con capas de atención provistas de un indexador disperso, sobre cuatro flujos de hiperconexión. Cada token activa 10 de los 512 expertos enrutados por capa, y el modelo incorpora además una tabla de embeddings de n-gramas de 51 000 millones de parámetros de la que solo se leen unas pocas filas por token. Dispone de un codificador de visión opcional y de una capa borrador MTP (multi-token prediction) incluida en el pack, lo que sugiere capacidad de decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El pack de Geode se generó cuantizando el checkpoint BF16 de Qwen con GPTQ; una actualización del 24 de noviembre de 2026 requantizó todos los expertos enrutados y las matrices de atención, DeltaNet y de expertos compartidos con el formato q4i, reduciendo la divergencia KL frente a BF16 de 0,189 a 0,155 con activaciones exactas y de 0,182 a 0,159 con activaciones int8. Los 49 archivos modificados (71,8 GB) se encuentran en `Q4/v2/` y se nombran en `Q4/geode.v2.json`.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen3.8-Flash-Next.
- Análisis de imágenes mediante codificador de visión opcional (add-on descargable en Geode 0.10.13 o superior; apagado no consume memoria).
- Modo de razonamiento (thinking) disponible, según se menciona en las mediciones del add-on de refusal.
- Decodificación especulativa mediante la capa borrador MTP incluida en el pack.
- Lectura eficiente de una tabla de n-gramas de 51 000 millones de parámetros, con dos variantes (FP8 o q4) seleccionables en la descarga.
- Add-on opcional «Fewer refusals» (272 KB) que actúa sobre las activaciones de las capas 8 a 33 para reducir rechazos, con un coste de 0,2-0,4 % de la velocidad de decodificación.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada (las pruebas del add-on de refusal citan inglés y ucraniano).

## Casos de uso

- Asistente personal sin conexión en Android: el modelo se ejecuta íntegramente en el teléfono mediante Geode, sin nube ni cuenta, lo que permite usarlo en entornos sin conectividad o con requisitos de privacidad estrictos.
- Análisis de fotos en el dispositivo: con el codificador de visión opcional activado, el modelo puede describir o interpretar imágenes sin enviarlas a un servidor, útil para aplicaciones de accesibilidad o catalogación personal.
- Pruebas de concepto de modelos de gran escala en móvil: investigadores pueden evaluar el comportamiento de un MoE de 180B en hardware de consumo y comparar velocidades entre teléfonos mediante la tabla pública de Geode.
- Generación de texto en segundo plano con contexto largo: la lectura selectiva de expertos y filas de la tabla de n-gramas permite mantener el modelo en almacenamiento y cargar solo lo necesario por token, adecuado para asistentes de escritura o resumen en el propio dispositivo.
- Evaluación de cuantización extrema: el pack sirve como referencia para estudiar la degradación de un MoE de gran tamaño cuantizado a 4 bits con GPTQ y escalas FP8, comparando las variantes de tabla FP8 y q4.
- Investigación sobre alineación y rechazos: el add-on «Fewer refusals» permite medir cómo cambia la tasa de rechazos ante peticiones dañinas (de 30/30 a 0/104 en inglés y de 29/30 a 0/30 en ucraniano) actuando solo sobre las activaciones.
- Despliegue en flotas de dispositivos gestionados: al no requerir nube, el modelo puede distribuirse en parques de teléfonos corporativos con Android 11 o superior y 12 GB de RAM, siempre que se acepten las velocidades de decodificación de unos 3 tokens/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente métricas de cuantización y velocidad:

| Metrica | Valor |
|---|---|
| Divergencia KL frente a BF16 (q4i, activaciones exactas) | 0,155 (frente a 0,189 de la versión anterior) |
| Divergencia KL frente a BF16 (q4i, activaciones int8) | 0,159 (frente a 0,182) |
| KL del add-on de refusal frente al modelo stock (PC, NVFP4 GPTQ) | 0,026 |
| Coincidencia del token superior con el add-on | 94,4 % |
| Rechazos de peticiones dañinas sin add-on (EN / UK) | 30/30 y 29/30 |
| Rechazos de peticiones dañinas con add-on (EN / UK) | 0/104 y 0/30 |
| Prompt de 2048 tokens (RedMagic 10 Pro, Snapdragon 8 Elite, 16 GB) | ~34 tokens/s en NPU + GPU; 44-48 tokens/s en NPU y NPU + CPU |
| Decodificación de respuestas (mismo dispositivo) | ~3 tokens/s |

## Requisitos de hardware

- RAM: 12 GB o más en el teléfono, con un presupuesto de memoria medido de 10,1 GB en el RedMagic 10 Pro.
- Almacenamiento libre: 125 GB con la tabla de n-gramas FP8 (por defecto) o 103 GB con la variante q4, que ahorra 22 GB a costa de respuestas algo menos precisas.
- Procesador: ARM de 64 bits con instrucciones de producto punto (ARMv8.2); sistema Android 11 o superior.
- Aceleración: el motor de Geode usa CPU, GPU, NPU y APU; las velocidades medidas combinan NPU + GPU o NPU + CPU.
- GPU de escritorio: no disponible; el pack está pensado para teléfonos y no carga en otros runtimes.
- Opciones de despliegue: exclusivamente la aplicación Geode (Google Play, versión 0.10.4 o superior; los archivos q4i actuales requieren 0.10.15 o superior). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 3 tokens/s de decodificación y 34-48 tokens/s de prellenado en un Snapdragon 8 Elite; la tabla pública de velocidades de Geode recoge mediciones por teléfono, chip y cantidad de RAM.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de benchmarks ni de otros modelos comparables de la misma categoría, por lo que no es posible establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Velocidad muy baja: unos 3 tokens/s de decodificación en un teléfono de gama alta, lo que limita su uso a tareas no interactivas o de nicho.
- Requisitos de hardware elevados para un dispositivo móvil: 12 GB de RAM y hasta 125 GB de almacenamiento libre.
- Formato propietario: los pesos no son GGUF y no cargan en otros runtimes; quedan atados a la aplicación Geode.
- Discrepancia en el recuento de parámetros: la model card indica 180 000 millones, mientras que el dato de safetensors del repo reporta 66 560 millones; conviene verificar la cifra antes de citarla.
- Idiomas soportados no documentados; las únicas referencias lingüísticas son pruebas en inglés y ucraniano.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- El add-on «Fewer refusals» elimina un comportamiento de seguridad del modelo: con el interruptor activado, la responsabilidad sobre el contenido generado recae en el usuario.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de este tipo; se recomienda validación humana en producción.
- Licencia Qwen Community License 1.0: revisar sus condiciones antes de cualquier uso comercial, incluida la redistribución del pack y del add-on.
- Las actualizaciones del pack pueden requerir descargar decenas de gigabytes; Geode 0.10.15 o superior actualiza en el sitio archivo a archivo cuando no hay espacio para ambas versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximilian228/Geode-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Sitio de Geode: https://geode.tifu.xyz
- Tabla pública de velocidades: https://geode.tifu.xyz/board
- Aplicación en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
