# dendriteholdings/Ingot-VI-Affine-9B

## Resumen

Ingot-VI-Affine-9B es un modelo de generacion de texto de tipo base, publicado por dendriteholdings como espejo publico de una submission ganadora en Ingot, un subnet de Bittensor donde los mineros cuantizan un modelo maestro fijo y el validador selecciona la copia que permanece mas cerca de el. El modelo deriva de dendriteholdings/Affine-9B-head mediante cuantizacion y se distribuye en formato GGUF con 8.953.803.264 parametros (aproximadamente 9B) y un tamano de repositorio de 6,0 GB.

Su relevancia no reside en una arquitectura nueva, sino en el proceso de seleccion: el modelo fue coronado por su fidelidad al maestro en BF16, medida como divergencia KL por token de respuesta (0,01542 frente a 0,01632 del modelo rey al que supero en la misma evaluacion). Esta pensado para ejecutarse con un fork especifico de llama.cpp (DendriteLabs, commit 40e2018), no con llama.cpp estandar.

No hay informacion disponible sobre licencia, idiomas soportados, longitud de contexto ni datos de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, inferido por el formato GGUF y el pipeline text-generation; no confirmado) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el artefacto publicado es una cuantizacion GGUF de 6,0 GB; no se detalla el esquema exacto (Q4, Q5, etc.) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (unico archivo citado: Ingot-VI-Affine-9B.gguf) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna, numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF o DPO. Lo que si documenta la model card es el procedimiento de cuantizacion: el modelo es la copia cuantizada de dendriteholdings/Affine-9B-head subida por un minero del subnet Ingot (hotkey 5H6FB6rrMwHxYc7qF9tjjN1E5tJTHcPwvaaSM67B3oxwPFda, uid 79), coronada a partir de la submission 957710c1-88c1-42fe-8528-4df7e1756e61.

La metrica de seleccion es la divergencia KL entre la distribucion del siguiente token del maestro BF16 y la del modelo, calculada por token de respuesta y ponderada por la cuota de cada dominio en las muestras. El modelo gano con KL 0,01542 frente a 0,01632 del modelo rey anterior. El GGUF conserva el layout y el tokenizador de dendriteholdings/Ingot-genesis-Affine-9B-6GB, con pesos propios del minero.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Cuantizacion GGUF orientada a inferencia con llama.cpp (fork Dendrite).
- No se documentan capacidades de razonamiento explicito, tool calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de fidelidad de cuantizacion: usar el modelo como referencia de un pipeline de cuantizacion, comparando la KL por token frente al maestro BF16 para validar nuevas tecnicas de compresion.
- Investigacion en subnets de Bittensor: reproducir el esquema de validacion de Ingot ejecutando el modelo con el commit exacto de llama.cpp y midiendo la divergencia frente al maestro.
- Despliegue local en GPU de consumo: al ser un GGUF de 6,0 GB, cabe en tarjetas con 8 GB o mas de VRAM para experimentacion y pruebas de concepto.
- Servidor de inferencia ligero: levantarlo con llama-server (fork Dendrite, -ngl 99, flash attention activada) para prototipos de chat interno.
- Estudio de artefactos de cuantizacion: analizar como afecta el layout y tokenizador heredados de Ingot-genesis-Affine-9B-6GB a la calidad de la generacion.
- Comparativa de esquemas de compresion: confrontar la KL de este modelo con otras cuantizaciones del mismo maestro para decidir que esquema desplegar.

## Benchmarks y rendimiento

Unica metrica publicada en la informacion disponible: divergencia KL por token de respuesta frente al maestro BF16.

| Metrica | Ingot-VI-Affine-9B | Modelo rey anterior |
|---|---|---|
| KL(maestro ‖ modelo), evaluacion ganadora | 0,01542 | 0,01632 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF ocupa 6,0 GB, por lo que se necesita al menos ~6-7 GB de VRAM para cargar los pesos completos en GPU; con offload parcial puede ejecutarse con menos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); en datacenter, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: exclusivamente el fork DendriteLabs de llama.cpp en el commit 40e2018 (stock llama.cpp no lo ejecuta). Comando de referencia: `build/bin/llama-server -m Ingot-VI-Affine-9B.gguf -ngl 99 -fa on --jinja`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VI-Affine-9B | 8,95B | no disponible | KL 0,01542 frente al maestro | no disponible | GGUF, fork Dendrite de llama.cpp |
| dendriteholdings/Affine-9B-head | no disponible | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| dendriteholdings/Ingot-genesis-Affine-9B-6GB | no disponible | no disponible | no disponible | no disponible | GGUF, mismo layout y tokenizador |

No se dispone de datos suficientes para comparar con modelos de proposito general de tamano similar (por ejemplo, familias de 7B-9B ampliamente conocidas), ya que no hay benchmarks estandar publicados para este modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- No funciona con llama.cpp estandar; requiere el fork DendriteLabs en el commit 40e2018, lo que limita la portabilidad y el soporte a largo plazo.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El modelo es una cuantizacion de un maestro; su calidad depende de la fidelidad de la compresion y puede degradarse en dominios poco representados en la evaluacion.
- El proceso de seleccion optimiza la KL frente al maestro, no necesariamente el rendimiento en tareas concretas; no hay benchmarks de tareas reales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion externa.
- La model card no documenta el esquema exacto de cuantizacion ni la arquitectura interna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VI-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-6GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
