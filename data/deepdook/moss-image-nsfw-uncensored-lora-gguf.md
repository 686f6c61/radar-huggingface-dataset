# DEEPDOOK/Moss-image-nsfw-uncensored-lora-GGUF

## Resumen
MOSS-image-nsfw-uncensored-lora-GGUF es un adaptador LoRA de generación de imágenes (text-to-image) publicado por el usuario DEEPDOOK. No contiene un modelo completo: empaqueta en formato GGUF dos conversiones F16 de los LoRA de fotografía para adultos del repositorio `axiomofmind/Moss-image-nsfw-uncensored-lora`, pensadas para aplicarse en tiempo de inferencia sobre el modelo base `axiomofmind/Moss-Image-SFT-GGUF`.

El adaptador está orientado al modelo MOSS, un transformer de difusión que se combina con un codificador de texto Qwen3.5-9B, un tokenizer oficial de MOSS y un VAE oficial de MOSS/FLUX.2. Su función es desplazar el estilo de salida hacia contenido para adultos sin fusionar los pesos, de modo que la intensidad del adaptador sea ajustable con cualquier cuantización del modelo base y en un motor compatible como `stable-diffusion.cpp`.

Su relevancia es acotada pero técnica: demuestra la aplicación en runtime de LoRA en GGUF para el ecosistema MOSS (504 tensores LoRA aplicados de 504 en las pruebas del autor, rango 16 y alpha 16). El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, un tamaño de 0,2 GB y licencia Apache 2.0, con etiqueta de contenido no apto para todos los públicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un transformer de difusión MOSS; rango 16, alpha 16 |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado y no debe inferirse del tamaño) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Adaptadores en F16 GGUF (504 tensores LoRA F16 cada archivo); el modelo base debe aportarse en GGUF, con Q8_0 validado y Q4_K_S declarado compatible por arquitectura |
| Idiomas soportados | No disponible (la model card no declara idiomas; el codificador de texto es Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA F16); el peso base no se incluye |

Detalles de los dos archivos incluidos:

| Archivo | Tamaño | Tensores | SHA-256 | Escala recomendada |
|---|---:|---:|---|---|
| `MOSS-Image-NSFW-Uncensored-LoRA-F16.gguf` | 70,9 MiB | 504 F16 | `2C3E044A3331A94416ED91610CCD5135DF0F79F0CB3D5DB5983DE0FB5DFA5603` | 0,7 (checkpoint original de 2.000 pasos sobre 221 imágenes) |
| `MOSS-Image-NSFW-Uncensored-LoRA-Alternative-1750-F16.gguf` | 70,9 MiB | 504 F16 | `6366D060B9653C5B72C0694238A09B01787F3CA610E7F27AF051A5AED8FFF7D8` | 0,8 (checkpoint de 1.750 pasos sobre 130 imágenes, por defecto actual) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 16 y alpha 16 con 504 tensores en F16, empaquetado en GGUF para ser inyectado en el transformer de difusión MOSS en tiempo de inferencia (`--lora-apply-mode at_runtime` en `stable-diffusion.cpp`). Los tensores apuntan a las capas del transformer base; el repositorio no incluye el transformer de difusión, ni el codificador de texto Qwen3.5-9B, ni el tokenizer, ni el VAE. El disparador aprendido es `moss_xvstyle`, que debe colocarse al inicio del prompt.

En cuanto a los datos de entrenamiento, la model card indica dos checkpoints: uno original de 2.000 pasos sobre 221 imágenes y otro enfocado de 1.750 pasos sobre 130 imágenes, procedentes de los LoRA fuente de `axiomofmind/Moss-image-nsfw-uncensored-lora`. No se documenta el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO; en un adaptador de difusión esos métodos no son el entrenamiento habitual y aquí no se especifican. No se declara ninguna innovación técnica adicional más allá de la conversión a GGUF y la aplicación en runtime sobre cuantizaciones del modelo base.

## Capacidades
- Generación de imágenes text-to-image a 1024×1024 en las pruebas del autor (30 pasos, CFG 3, euler/discrete, flow shift 5, seed 42).
- Desplazamiento de estilo y contenido del modelo base hacia fotografía para adultos mediante el disparador `moss_xvstyle` y la etiqueta `<lora:...:escala>`.
- Intensidad del adaptador ajustable por escala sin re-fusionar pesos: 0,7 para el checkpoint original y 0,7–0,9 (0,8 como punto de partida) para el checkpoint alternativo de 1.750 pasos.
- Compatibilidad con el modelo base cuantizado: el autor valida Q8_0 y declara que Q4_K_S usa la misma arquitectura y objetivos LoRA.
- Independencia del peso base: el mismo LoRA GGUF sirve para distintas cuantizaciones del transformer MOSS.
- No dispone de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni capacidades conversacionales: es exclusivamente un adaptador generativo de imagen.
- Multilingüismo: no declarado. La descripción del prompt la procesa el codificador Qwen3.5-9B, pero el repositorio no documenta idiomas soportados.

## Casos de uso
- Generación de fotografía editorial para adultos con estilo controlado: se invoca `sd-cli` con `--cfg-scale 3 --steps 30 --sampling-method euler --scheduler discrete --flow-shift 5` y un prompt que empiece por `moss_xvstyle`; el LoRA desplaza el estilo hacia el dominio fotográfico sin sustituir el modelo base.
- Producción de conjuntos de imágenes coherentes por serie: al fijar la misma seed y las mismas condiciones de muestreo (seed 42, 1024×1024, 30 pasos), el adaptador permite reproducir variantes del mismo look variando solo el texto del prompt, útil para catálogos editoriales.
- Ajuste fino de intensidad sin reentrenar: el rango de escala 0,7–0,9 permite calibrar cuánta influencia del adaptador se aplica por lote, lo que facilita pruebas A/B de estilo con un único archivo GGUF.
- Despliegue en entornos con GPU de gama media: al ser un LoRA en runtime de 70,9 MiB, la carga adicional frente al transformer base es mínima, de modo que la limitación real es la cuantización del MOSS base y el codificador Qwen3.5-9B, no el adaptador.
- Investigación sobre LoRA GGUF en difusión: el repositorio documenta la validación de 504/504 tensores aplicados en `stable-diffusion.cpp`, por lo que sirve como caso reproducible para estudiar el camino `at_runtime` frente a la fusión previa de pesos.
- Integración en flujos de trabajo locales con `stable-diffusion.cpp`: los scripts de PowerShell y Bash incluidos en `examples/` permiten automatizar lotes mediante los selectores `primary` y `alternative` sin tocar el modelo base.
- Evaluación comparativa de checkpoints: la model card recoge comparaciones con las mismas condiciones entre el SFT Q8_0 sin adaptador, el checkpoint primario a 0,7 y el alternativo a 0,8, útil como plantilla de protocolo de evaluación reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card documenta únicamente una validación cualitativa con imagen: siete prompts explícitos para adultos comparados en tres columnas (SFT Q8_0 sin adaptador, SFT Q8_0 con LoRA primario a 0,7 y SFT Q8_0 con LoRA alternativo a 0,8), con las mismas condiciones fijas (modelo base, codificador de texto, VAE, 1024×1024, 30 pasos, CFG 3, euler/discrete, flow shift 5, seed 42). El único dato numérico de ejecución es que `stable-diffusion.cpp` informó de 504 de 504 tensores LoRA aplicados en todas las ejecuciones con adaptador. No hay métricas objetivas (FID, CLIP score, similitud de prompt) publicadas.

## Requisitos de hardware
- El adaptador en sí ocupa 70,9 MiB por archivo, por lo que su carga adicional en memoria es despreciable; los requisitos reales vienen del transformer MOSS base y del codificador de texto.
- El repositorio no publica cifras de VRAM. El autor valida Q8_0 y menciona Q4_K_S como compatible; no se ofrecen mediciones de consumo ni tiempo por imagen.
- Componentes obligatorios: transformer compatible de `Moss-Image-SFT-GGUF`, build de `stable-diffusion.cpp` con soporte MOSS, codificador de texto Qwen3.5-9B, tokenizer oficial de MOSS y VAE oficial de MOSS/FLUX.2.
- GPU recomendadas: no disponibles en la documentación aportada.
- Viabilidad en GPU de consumo: no confirmada. La model card no indica que se haya ejecutado en consumer GPU y no se deben inferir tamaños de pesos a partir del recuento de parámetros del repositorio.
- Despliegue: la ruta documentada es `stable-diffusion.cpp` (`sd-cli`) con `--lora-model-dir`, `--lora-apply-mode at_runtime` y la etiqueta `<lora:archivo:escala>` dentro del prompt; los transformers cuantizados seleccionan automáticamente la aplicación de LoRA en runtime según la model card. No se mencionan vLLM, Ollama ni TGI, que no aplican a este pipeline de difusión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `DEEPDOOK/Moss-image-nsfw-uncensored-lora-GGUF` | LoRA GGUF sobre MOSS para contenido para adultos | 70,9 MiB por archivo; 504 tensores F16 | No aplica | Validación cualitativa con 7 prompts; 504/504 tensores aplicados | Apache 2.0 | Publicado, 0 descargas |
| `axiomofmind/Moss-image-nsfw-uncensored-lora` | LoRA fuente en formato original | No disponible | No aplica | Origen de las conversiones GGUF | No disponible en la información | Publicado en Hugging Face |
| `axiomofmind/Moss-Image-SFT-GGUF` | Modelo base MOSS en GGUF (text-to-image) | No disponible | No disponible | Q8_0 validado con LoRA; Q4_K_S compatible | No disponible en la información | Publicado en Hugging Face |
| Otros LoRA de estilo para MOSS | Adaptadores de estilo (p. ej. `xvstyle`) | No disponible | No aplica | Evaluaciones citadas en la model card (plan de prompts) | No disponible | No disponible |

La comparación cuantitativa no es posible con los datos aportados: no hay parámetros, benchmarks ni mediciones de rendimiento publicados para ninguna de las alternativas. La diferencia principal frente al LoRA fuente es el formato: GGUF F16 para aplicación en runtime en `stable-diffusion.cpp` en lugar de los ficheros originales.

## Limitaciones y advertencias
- Contenido para adultos explícito. La model card restringe el uso a adultos en jurisdicciones donde ese contenido sea lícito y prohíbe expresamente su empleo con menores o sujetos de edad ambigua, abuso, explotación, coacción, imágenes no consentidas o representaciones sexualizadas de personas reales identificables sin consentimiento explícito.
- No es un modelo autónomo: sin el transformer base MOSS, el codificador Qwen3.5-9B, el tokenizer y el VAE el repositorio no puede ejecutarse. Descargar solo este repositorio no produce ninguna imagen.
- Riesgo de alucinación y artefactos propios de la difusión: la model card no documenta métricas de fidelidad al prompt ni de coherencia anatómica, y la validación es cualitativa sobre siete prompts.
- Ajuste de hiperparámetros: el autor indica que la guía (CFG) distinta de 3 no se probó para esta conversión GGUF. Las escalas recomendadas son específicas de cada checkpoint (0,7 para el original, 0,8 como punto de partida para el alternativo).
- El disparador `moss_xvstyle` debe ir al inicio del prompt; omitirlo elimina el efecto del adaptador, como muestra la columna sin adaptador de la validación.
- Licencia Apache 2.0, que permite uso comercial, pero la restricción de contenido adulto es una condición de uso declarada por el autor y debe respetarse por encima de la permisividad de la licencia.
- Estado de adopción mínimo: 0 descargas y 0 me gusta, creado y actualizado el 2026-12-31; sin evidencia de uso en producción ni soporte comunitario.
- Recuento de parámetros no verificado: no se deben derivar requisitos de VRAM o tamaños de pesos del contador del repositorio.
- Idiomas no declarados: el comportamiento con prompts en castellano u otros idiomas no está documentado.
- Archivado de checkpoints: el selector histórico `primary` apunta a un checkpoint que la fuente ha archivado en `original-checkpoint-2000/`, por lo que su disponibilidad a largo plazo depende del repositorio de origen.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/DEEPDOOK/Moss-image-nsfw-uncensored-lora-GGUF
- LoRA fuente: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- Modelo base GGUF: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- `stable-diffusion.cpp`: https://github.com/leejet/stable-diffusion.cpp
- Papers, blog y demos: no disponibles en la información proporcionada.
