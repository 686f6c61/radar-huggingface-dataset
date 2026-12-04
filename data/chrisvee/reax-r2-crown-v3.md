# chrisvee/reax-r2-crown-v3

## Resumen

reax-r2-crown-v3 es un modelo publicado en Hugging Face por el usuario chrisvee bajo licencia Apache 2.0. Por los tags del repositorio (gemma4, reax) y el contenido de su model card, se trata de un candidato privado de la ronda 2 del proyecto REAX, un experimento de ajuste o mezcla de modelos (model soup) sobre una base de la familia Gemma 4, con una configuracion interna denominada karpo-decision-31B. El autor indica que el acceso es solo mediante aprobacion manual y que los detalles se revelaran mas adelante, por lo que la informacion tecnica publica es practicamente nula.

El repositorio ocupa 62,6 GB en formato safetensors, un tamano coherente con pesos en precision bf16/fp16 de un modelo de aproximadamente 30 000 millones de parametros, lo que encaja con la referencia "31B" del nombre interno de la configuracion. No obstante, no se confirma oficialmente el numero de parametros, la longitud de contexto, los idiomas soportados ni el pipeline de uso.

Su relevancia actual es limitada y fundamentalmente experimental: se trata de un artefacto de una competicion o proceso interno de seleccion de modelos (rondas, "crown", "soup"), sin benchmarks publicados, sin model card detallada y con un numero muy bajo de descargas (28) y cero likes en el momento de la consulta. Resulta util como referencia para quienes sigan el ecosistema REAX, pero no es un modelo recomendable para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag gemma4 sugiere base de la familia Gemma 4; detalles no confirmados) |
| Parametros totales | no disponible (el nombre interno "karpo-decision-31B" sugiere ~31B; tamano del repo de 62,6 GB en safetensors, compatible con ~30B en bf16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna mas alla del tag gemma4, que apunta a que el modelo deriva de un checkpoint de la familia Gemma 4 de Google DeepMind. El nombre del repositorio y la model card ("reax-g2-soup1", "round-2 generalist candidate", "karpo-decision-31B setup") sugieren una tecnica de model soup, es decir, la combinacion de los pesos de varios checkpoints ajustados para promediar sus capacidades, aplicada a una configuracion base de aproximadamente 31 000 millones de parametros.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, modos de razonamiento). La model card indica explicitamente que los detalles se publicaran tras la "reveal", por lo que cualquier afirmacion adicional seria especulativa.

## Capacidades

- Generacion de texto: capacidad esperable por herencia de la base Gemma, pero no verificada ni documentada.
- Razonamiento y matematicas: no documentado.
- Generacion de codigo: no documentado.
- Vision: no disponible; el tag gemma4 no confirma si la variante base es multimodal.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio esta vacio.
- Modos especiales (thinking, audio, etc.): no documentados.

## Casos de uso

- Evaluacion comparativa interna: usar el modelo como candidato adicional en una bateria de pruebas propia frente a la base Gemma 4 sin ajustar, para medir el efecto del promediado de pesos (soup) sobre tareas de razonamiento y generacion.
- Investigacion sobre model soups: replicar el proceso de combinacion de checkpoints sobre una base de ~31B y comparar la estabilidad del ajuste fino resultante con este artefacto de referencia.
- Experimentacion academica con modelos de gran tamano: al estar bajo Apache 2.0, permite estudiar el comportamiento de un checkpoint de ~30B en tareas controladas sin restricciones de uso comercial.
- Generacion de texto asistida en entornos de laboratorio: prototipado de asistentes de redaccion o resumen con contexto largo, siempre que se valide primero la ventana de contexto real del modelo.
- Base para ajuste fino propio: partir de estos pesos y aplicar LoRA o QLoRA sobre dominios especificos, aprovechando que el formato safetensors es compatible con las herramientas habituales (Transformers, PEFT, TRL).
- Analisis de robustez y sesgos: someter el modelo a suites de evaluacion de sesgo y alucinacion para documentar el comportamiento de una mezcla de checkpoints frente a un modelo entrenado de forma convencional.
- Despliegue experimental en inferencia: servirlo con vLLM o TGI en una unica GPU de 80 GB para medir throughput y latencia antes de considerar cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~30 000 millones de parametros, en bf16/fp16 se necesitan aproximadamente 60-64 GB de VRAM (coincide con los 62,6 GB del repositorio); en cuantizacion de 8 bits, unos 32-35 GB; en 4 bits, unos 17-20 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precision completa; dos RTX 4090 (24 GB cada una) o una RTX 6000 Ada (48 GB) para cuantizacion de 8 bits; una RTX 4090 o RTX 3090 para 4 bits con contexto reducido.
- Cabe en GPU de consumo: si, en configuraciones de 4 bits (RTX 3090/4090 con 24 GB), con limitaciones de contexto y velocidad; en 8 bits requiere al menos 48 GB.
- Opciones de despliegue: Transformers, vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF (no se distribuye GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reax-r2-crown-v3 | no confirmado (~31B por el nombre interno) | no disponible | Apache 2.0 | Hugging Face, acceso por aprobacion manual | Sin benchmarks ni model card detallada |
| Gemma 4 (base, familia) | no disponible en la informacion | no disponible | licencia Gemma (terminos propios) | publico | Base probable del modelo; referencia natural de comparacion |
| Gemma 3 27B | 27B | 128K (segun model card publica de Gemma 3) | licencia Gemma | publico | Alternativa de tamano similar con documentacion completa |
| Qwen2.5 32B | 32B | 128K | Apache 2.0 | publico | Alternativa abierta de tamano comparable con benchmarks publicados |

La comparacion con Gemma 4 no puede completarse porque no se dispone de sus especificaciones en la informacion proporcionada; las filas de Gemma 3 27B y Qwen2.5 32B se incluyen como referencias de categoria y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Ausencia total de documentacion tecnica: no hay model card detallada, ni ficha de datos de entrenamiento, ni evaluacion de sesgos.
- Sin benchmarks publicados: no es posible estimar su calidad relativa frente a la base Gemma 4 ni frente a otras alternativas.
- Riesgo de alucinacion desconocido: al no haberse evaluado, no se puede acotar su tasa de errores factuales.
- Idiomas no declarados: se desconoce si conserva el multilingue de la base o si el promediado de pesos lo ha degradado.
- Proceso de model soup opaco: la combinacion de checkpoints puede producir comportamientos erraticos no reflejados en ninguna evaluacion publica.
- Acceso restringido: la model card indica aprobacion manual, lo que limita su uso y su reproducibilidad.
- Licencia Apache 2.0 declarada, pero conviene verificar que los pesos derivados de una base Gemma respetan los terminos de la licencia original de Google, que puede imponer restricciones adicionales al uso comercial.
- No apto para produccion sin evaluacion propia: sin datos de contexto, latencia ni robustez, su uso en entornos reales requiere una validacion exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/chrisvee/reax-r2-crown-v3
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
