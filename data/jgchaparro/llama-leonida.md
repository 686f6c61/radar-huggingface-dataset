# jgchaparro/Llama-Leonida

## Resumen

Leonida es un modelo de traducción bidireccional entre griego moderno y tsaconio (tsakonian), una lengua helénica en peligro crítico según la UNESCO que se habla en el este del Peloponeso y desciende en gran medida del dórico lacónico antiguo. Lo desarrolla jgchaparro en el marco del proyecto Tsakonian Digital, y su nombre homenajea al rey espartano Leónidas por ese linaje lacónico.

Técnicamente es un ajuste fino del modelo base ilsp/Llama-Krikri-8B-Instruct-v1.5 (Llama 3.1 de 8B con preentrenamiento continuado en griego por ILSP, Athena Research Center), con 8.202.227.712 parámetros en pesos completos de 16 bits (repo de 16,4 GB). Se entrenó en dos fases: ajuste supervisado (SFT) sobre 17.541 pares de frases y, después, aprendizaje por refuerzo con GRPO sobre 2.033 pares adicionales no vistos en la primera fase.

Su relevancia radica en que aborda un caso extremo de baja资源: una lengua con muy pocos hablantes y escasos recursos digitales, empleando únicamente datos abiertos y sin usar los conjuntos de validación o benchmark en el entrenamiento. El modelo obtiene chrF++ 84,64, BLEU 72,63 y TER 15,65 en el benchmark TDB en modo greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1 8B Instruct, base ilsp/Llama-Krikri-8B-Instruct-v1.5) |
| Parametros totales | 8.202.227.712 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con longitud máxima de secuencia de 768 tokens en SFT) |
| Tipos de cuantizacion | 16 bits en este repo; GGUF Q8_0 en repositorio separado |
| Idiomas soportados | Griego moderno (el) y tsaconio |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (transformers); GGUF Q8_0 disponible aparte |

## Arquitectura y entrenamiento

El modelo es un decoder-only de tipo Llama 3.1 8B Instruct, partiendo de ilsp/Llama-Krikri-8B-Instruct-v1.5, un checkpoint con preentrenamiento continuado en griego por parte de ILSP (Athena Research Center). Sobre esa base se aplicó primero un ajuste supervisado con LoRA en bf16 usando Unsloth (rango 64, alfa 64, sin dropout, sobre todas las proyecciones de atención y MLP), optimizador AdamW de 8 bits, tasa de aprendizaje 0,0002 con decaimiento coseno, calentamiento del 3 %, weight decay 0,01, tamaño de lote efectivo de 16, longitud máxima de secuencia de 768, hasta 3 épocas (6.579 pasos) y semilla 3407. La pérdida se calcula solo sobre la respuesta, y la selección de checkpoints se hizo cada 750 pasos midiendo chrF++ greedy sobre 400 traducciones de validación (200 pares en ambas direcciones).

La segunda fase aplicó GRPO (con la pérdida Dr. GRPO de TRL y sin término KL) continuando el adaptador de SFT, muestreando 8 traducciones por prompt a temperatura 0,9. La recompensa combina mitad chrF++ de frase y mitad (1 − TER), más 0,2 por coincidencia exacta, con penalizaciones por defectos ausentes en la referencia (errores del verificador de alineamiento, circunflejo incorrecto en τσ̑, repeticiones). Se descartaron 265 prompts cuya muestra de SFT obtenía recompensa idéntica en las 8 salidas, quedando 3.801. Se usó tasa de aprendizaje 0,00001, calentamiento del 5 %, 16 prompts por actualización y 400 actualizaciones, con selección de checkpoint por chrF++ de validación cada 50 actualizaciones. El adaptador publicado corresponde a la actualización 250 de GRPO, posteriormente fusionado en los pesos de 16 bits.

Los datos provienen exclusivamente de fuentes abiertas: tsakonika.online (sitio de Panos Marneris) y publicaciones de Michael Deffner. Los textos de Marneris se convirtieron a la ortografía Kostakis y se revisaron. El conjunto SFT contiene 17.541 pares tsaconio–griego usados en ambas direcciones (35.082 ejemplos) y GRPO añade 2.033 pares (4.066 prompts) restringidos a 5–40 palabras en tsaconio. Los conjuntos de validación y benchmark son divisiones separadas que no se usaron en ninguna de las dos fases.

## Capacidades

- Traducción bidireccional griego moderno ↔ tsaconio con un solo modelo.
- Lectura y escritura del tsaconio en la ortografía Kostakis, con diacríticos combinados (τσ̑, σ̌, κ̔, ν̇, λ̣, ν̂, α̈).
- Decodificación greedy determinista para traducciones reproducibles.
- Respuesta estrictamente centrada en la traducción: el prompt del sistema le indica que devuelva solo la traducción, sin texto adicional.
- Uso de la plantilla de chat de Llama 3.1 con roles de sistema y usuario y campos de idioma de origen y destino.
- Capacidad de traducción en ambas direcciones dentro del mismo checkpoint, sin necesidad de dos modelos separados.
- Aprendizaje por refuerzo GRPO orientado a métricas de traducción (chrF++, TER) además del ajuste supervisado.

## Casos de uso

- Digitalización de materiales en tsaconio: convertir textos transcritos del tsaconio a griego moderno para facilitar su consulta por parte de hablantes de griego, aprovechando el modelo entrenado en la ortografía Kostakis.
- Traducción comunitaria y educativa: traducir frases cotidianas del griego al tsaconio en materiales didácticos o aplicaciones de aprendizaje de lenguas en peligro, dado que el modelo cubre ambas direcciones con chrF++ 84,64 en validación.
- Edición digital de corpus: en pipelines de tratamiento de archivo, usar el modelo como paso intermedio para glosar textos de Michael Deffner y de tsakonika.online, que son precisamente las fuentes de entrenamiento.
- Preservación lingüística y documentación: generar traducciones de trabajo para investigadores que necesiten aproximaciones rápidas al significado de pasajes en tsaconio, sujetas a revisión humana dado el riesgo residual de error.
- Despliegue en entornos con recursos limitados: usar las variantes GGUF Q8_0 (Llama-Leonida-GGUF) o destiladas como Leonida-Distilled (NLLB-200 1.3B) y Leonida-Micro/D6 para hardware más modesto o para aplicaciones móviles.
- Integración en servicios de traducción de bajo volumen: servir el modelo en un endpoint de inferencia de texto con transformers o text-generation-inference, limitando el contexto de entrada a los rangos de longitud entrenados (los pares de GRPO iban de 5 a 40 palabras en tsaconio).
- Generación de datos sintéticos: emplear las traducciones del modelo para expandir corpus paralelos de tsaconio y griego en el proyecto Tsakonian Digital, tal como se hizo para entrenar Leonida-Distilled.
- Prototipado de interfaces bilingües: incorporar el modelo tras una capa de plantilla de chat Llama 3.1 para ofrecer traducción griego–tsaconio en aplicaciones de museos o centros culturales del Peloponeso.

## Benchmarks y rendimiento

La model card reporta resultados sobre el benchmark TDB en modo greedy, entre corchetes el intervalo de confianza de chrF++:

| Metrica | Valor |
|---|---|
| chrF++ | 84,64 [83,24; 86,02] |
| BLEU | 72,63 |
| TER | 15,65 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, ni comparaciones cuantitativas con otros modelos traductores de tsaconio.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: con 8,2 mil millones de parámetros, los pesos ocupan aproximadamente 16,4 GB, más overhead de activaciones y KV cache; en la práctica se recomienda una GPU con 24 GB o más para cargar el checkpoint en bf16 sin cuantizar.
- GPU recomendadas para los pesos completos: A100 40/80 GB, H100, L40S; en gama de consumo, RTX 3090 o RTX 4090 de 24 GB permiten cargarlo en bf16 con margen ajustado.
- Con cuantización GGUF Q8_0 (Llama-Leonida-GGUF), el consumo baja a unos 9 GB aproximadamente, lo que permite GPU de consumo de 12 GB o inferencia parcial en CPU mediante llama.cpp.
- Variantes ligeras para hardware reducido: Leonida-Distilled (NLLB-200 1.3B), Leonida-Micro y Leonida-D6 (decoder de 6 capas), pensadas para máquinas modestas.
- Opciones de despliegue: transformers (código de ejemplo en la model card con device_map="auto"), llama.cpp, Ollama, LM Studio a través del repositorio GGUF, y text-generation-inference dado el tag endpoints_compatible.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el check de pesos completos ocupa 16,4 GB en el Hub, por lo que conviene prever espacio de disco y memoria de alojamiento equivalente.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible con otros modelos especializados en traducción de tsaconio. Las alternativas propias del mismo proyecto, que permiten una comparación solo cualitativa:

| Modelo | Base | Parametros | Uso | Disponibilidad |
|---|---|---|---|---|
| Llama-Leonida | Llama-Krikri-8B-Instruct-v1.5 | 8,2B (16 bits) | Traducción griego↔tsaconio, calidad máxima | Hugging Face (este repo) |
| Llama-Leonida-lora | Llama-Krikri-8B-Instruct-v1.5 | Adaptador LoRA | Mismo modelo como adaptador, para reutilizar la base | Hugging Face |
| Llama-Leonida-GGUF | Destilación del anterior | ~8B en Q8_0 | Inferencia local en llama.cpp/Ollama/LM Studio | Hugging Face |
| Leonida-Distilled | NLLB-200 1.3B | 1,3B | Hardware ligero | Hugging Face |
| Leonida-Micro | Leonida-Distilled | No disponible | Ligero, con vocabulario consciente del tsaconio | Hugging Face |
| Leonida-D6 | Leonida-Micro | No disponible | Decoder de 6 capas, más rápido | Hugging Face |
| Llama-Leonida-1 (versión previa) | Llama-Krikri-8B-Instruct-v1.5 | No disponible | Versión anterior, actualización 350 de otro entrenamiento; no es el modelo del paper | Hugging Face |

Frente a un traductor genérico multilingüe como NLLB-200 (baseline posible pero sin datos de rendimiento en tsaconio en esta información), Leonida incorpora entrenamiento específico en el par, aunque los datos comparativos no están disponibles.

## Limitaciones y advertencias

- Solo se ha entrenado con textos abiertos de tsakonika.online (Marneris) y publicaciones de Deffner, de modo que la cobertura de variedades, registros y épocas es limitada.
- El tsaconio debe escribirse en la ortografía Kostakis con diacríticos combinados; otras ortografías traducen peor.
- Los pares de GRPO se restringieron a 5–40 palabras en tsaconio y el SFT a una longitud máxima de secuencia de 768 tokens; el comportamiento fuera de estos rangos de longitud no está validado.
- La licencia es llama3.1, con las restricciones del acuerdo de licencia de Llama 3.1: es necesario revisar las condiciones aplicables al uso comercial, en particular para organizaciones por encima de los umbrales de usuarios activos mensuales que fija dicha licencia.
- Existen repositorios anteriores (Llama-Leonida-1, -1-lora y -1-GGUF) de un entrenamiento previo, que no son el modelo publicado en el paper: conviene usar los repositorios actuales sin el sufijo "-1".
- No se han publicado evaluaciones de sesgo, de seguridad ni pruebas adversarias en la información disponible.
- El tamaño del repo (16,4 GB) y el formato de weights completos obligan a prever infraestructura de memoria y almacenamiento adecuados.
- El uso del modelo como componente de traducción en producción debería acompañarse de revisión humana: el benchmark se limita a TDB y la métrica chrF++ se obtuvo en modo greedy.
- El tag de idioma de la Hub solo incluye el (griego), y las descargas son 81 y los "likes" 0: la validación pública por parte de la comunidad es todavía muy escasa (modelo creado en diciembre de 2026).

## Enlaces

- Modelo principal (pesos fusionados en 16 bits): https://huggingface.co/jgchaparro/Llama-Leonida
- Adaptador LoRA: https://huggingface.co/jgchaparro/Llama-Leonida-lora
- Versión GGUF Q8_0: https://huggingface.co/jgchaparro/Llama-Leonida-GGUF
- Versión destilada: https://huggingface.co/jgchaparro/Leonida-Distilled
- Variante Micro: https://huggingface.co/jgchaparro/Leonida-Micro
- Variante D6: https://huggingface.co/jgchaparro/Leonida-D6
- Modelo base: https://huggingface.co/ilsp/Llama-Krikri-8B-Instruct-v1.5
- Proyecto Tsakonian Digital: https://tsakoniandigital.com
- Fuente de textos tsaconios: https://tsakonika.online
- Unsloth (herramienta de ajuste LoRA): https://github.com/unslothai/unsloth
