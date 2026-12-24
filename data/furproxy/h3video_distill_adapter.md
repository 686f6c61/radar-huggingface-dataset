# furproxy/h3video_distill_adapter

## Resumen

`h3video_distill_adapter` es un adaptador de entrenamiento (adapter) para el modelo de generacion de video MiniMax H3, publicado por el usuario furproxy en Hugging Face. No es un modelo generativo autonomo, sino un conjunto de pesos complementarios disenados para aplicarse sobre la base MiniMax H3 con el objetivo de mejorar la calidad de la generacion en audio, imagen y video durante y despues del proceso de destilacion o ajuste fino.

El adaptador aborda problemas concretos de la generacion audiovisual: bandas y artefactos en gradientes suaves (banding), perdida de detalle fino, saturacion excesiva en cierres de contraste y sobreoscilacion de croma en senales de alto ruido (high-sigma). Segun la model card del autor, la version `v15` (`v15e_s210`) reduce en un 65% la sobreoscilacion de croma en video HD no visto a resolucion 960p y reduce a la mitad la pendiente de contraste en el mismo escenario, manteniendo una mayor fidelidad en imagenes y audio.

El repositorio ocupa 6,2 GB y se distribuye bajo licencia CC-BY-4.0. La pipeline no esta declarada en los metadatos y no se indica la arquitectura interna ni el numero de parametros. El autor recomienda un setup especifico de entrenamiento (0,7x de learning rate en imagenes para los bloques 0-1; image shift 5, video shift 12, audio shift 3; SOAR/cfg en rango 2-5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador de entrenamiento para MiniMax H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (tamano de repo: 6,2 GB) |
| Pipeline | no disponible |
| Version de referencia | `v15` (`v15e_s210`) frente a `v14` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del adaptador. Por la descripcion de la model card se deduce que se trata de un conjunto de pesos que se integra en los bloques de un modelo de difusion de video (MiniMax H3) y que modifica el comportamiento de difusion condicionada por audio, imagen y video. El autor menciona explicitamente "bloques 0-1" y "bloques b40..49", lo que indica que el adaptador opera por bloque dentro de una red de difusion de profundidad apreciable, probablemente un transformer de difusion (DiT) con decenas de bloques.

En cuanto al regimen de entrenamiento, el autor declara haber probado el adaptador durante mas de 100.000 pasos efectivos (100k+ eff. steps) y recomienda aplicar un 0,7x de learning rate sobre imagenes para los bloques 0-1, con shifts de difusion distintos por modalidad (image shift 5, video shift 12, audio shift 3) y SOAR/cfg en el rango 2-5.

La model card reporta metricas especificas de entrenamiento y evaluacion, entre ellas el "Block Jacobian" en `p95 / max / b4xMax` (para imagen: 2,11 / 2,84 / 0,58 en `v15`, frente a 2,35 / 3,27 / 1,19 en `v14`; para video: 2,08 / 3,19 / 0,69 frente a 2,12 / 3,16 / 0,82). Tambien reporta metricas de audio (pendiente `b` de `sa=0.20 / 0.50 / 0.80`) con valores de 1,0001 / 1,0047 / 1,0366 en `v15` frente a 1,0030 / 1,0115 / 1,0719 en `v14`.

## Capacidades

- Generacion de video condicionada por audio, imagen y video (joint audio-video generation).
- Reduccion de banding y artefactos en gradientes suaves a bajo sigma (por ejemplo, `s=0.12`).
- Mejora de detalle fino en imagen y video.
- Control de sobreoscilacion de croma y cierre de contraste en senales HD de alto sigma.
- Estabilizacion de la respuesta a distintos valores de CFG (1,0 a 5,0) y de la diferencia condicionada/no condicionada.
- Soporte de entrenamiento con SOAR y distintos shifts por modalidad.
- Compatibilidad declarada con audio en rangos de sigma `sa=0.20`, `0.50` y `0.80`.
- Sin capacidades declaradas de tool calling, agentes, razonamiento multi-paso ni multilingue, al tratarse de un adaptador generativo de medios.

## Casos de uso

- Generacion de video con audio sincronizado: el adaptador se integra sobre MiniMax H3 para producir clips con audio asociado, reduciendo las sobreoscilaciones de croma y el quemado de contraste que aparecen en senales HD de alto sigma.
- Produccion de imagen con gradientes suaves: util en escenas donde el banding en cielos, nieblas o degradados es un problema visible, gracias a la reduccion documentada de banding a `s=0.12` (0,217 frente a 0,234 en imagen en `v14`).
- Postprocesado o refino de video HD existente (960p): el adaptador muestra mejoras en video no visto a 960p, lo que permite usarlo como etapa de refinado sobre material ya generado.
- Flujos de trabajo de destilacion o fine-tuning: el adaptador esta pensado para entrenamiento continuado con shifts diferenciados por modalidad, por lo que es adecuado en pipelines donde se ajusta MiniMax H3 sobre datos propios.
- Servicios de generacion de contenido publicitario o creativo: al reducir el "burn" de contraste y el sesgo de croma, el output es mas estable para cadenas de postproduccion con correccion de color.
- Integracion en stacks de inferencia con CFG variable: el adaptador mantiene una respuesta plana entre CFG 1,0 y 5,0, lo que simplifica el tuning de guiado en produccion.
- Investigacion en difusion audiovisual: como banco de pruebas para estudiar sensibilidad por bloque (Block Jacobian) y el efecto de adaptadores sobre redes de difusion de video.

## Benchmarks y rendimiento

| Metrica (Base / Tamano de muestra) | `v14` | `v15` (`v15e_s210`) | Efecto declarado |
|---|---|---|---|
| Video HD 960p no visto (`n=12`), `s=0.65 / 0.85 / 0.94`, `C` | 1,005 / 1,008 / 1,020 | 1,000 / 1,003 / 1,007 | -65% sobreoscilacion de croma HD a alto sigma |
| Video HD 960p no visto (`n=12`), `s=0.65 / 0.85 / 0.94`, `L` | 1,006 / 1,009 / 1,030 | 1,001 / 1,002 / 1,015 | Pendiente de contraste HD a la mitad |
| IMG `ln18` `wEFF` `C / L` (`n=32`) | 1,030 / 1,024 | 1,011 / 1,005 | Elimina acumulacion al 90% de imagen sin desaturar |
| VID `ln18` `wEFF` `C / L` (`n=16`) | 1,011 / 1,021 | 1,003 / 1,010 | Elimina quemado 50/50 y 90% de video |
| IMG `s=0.94` `COND` vs `UNCOND` `C / L` (`n=20`) | 0,988/0,996 vs 0,953/0,959 | 0,989/0,991 vs 0,985/0,992 | COND y UNCOND dentro de 0,004 / 0,001 |
| VID `s=0.94` / `s=0.85` Multi-CFG Span `C / L` (`n=10`) | 0,014/0,008 / 0,003/0,001 | 0,009/0,006 / 0,002/0,002 | Plano entre CFG 1,0 y 5,0 |
| Audio `sa=0.20 / 0.50 / 0.80` pendiente `b` (`n=16`) | 1,0030 / 1,0115 / 1,0719 | 1,0001 / 1,0047 / 1,0366 | -50% sobreoscilacion de audio a alto sigma |
| Banding a bajo sigma `nch12` (`IMG / VID`) | 0,234 / 0,315 | 0,217 / 0,297 | Gradientes suaves mas limpios a `s=0.12` |
| Block Jacobian uniforme `IMG` `p95 / max / b4xMax` | 2,35 / 3,27 / 1,19 | 2,11 / 2,84 / 0,58 | Mitad de sensibilidad `b40..49`, sin pico `b28/29` |
| Block Jacobian uniforme `VID` `p95 / max / b4xMax` | 2,12 / 3,16 / 0,82 | 2,08 / 3,19 / 0,69 | Sensibilidad de profundidad completa mas plana |

Configuraciones de inferencia reportadas (paso `s500`):

| Config (`s500`) | `CHAR mse / DISC` | `GEN_VID` E/L `C` | `Luma` | `Sp90` | `cHi%` | `burn%` | `td` E/L |
|---|---|---|---|---|---|---|---|
| `BASE` | 0,5882 / -0,1456 | 21,76 / 20,16 | 112,9 / 99,4 | 183,8 / 166,1 | 1,22 / 0,85 | 6,79 / 6,57 | 8,34 / 6,74 |
| `SOAR=0 / CFG=1.0` | 0,2674 / +0,0293 | 21,73 / 21,11 | 112,1 / 99,9 | 154,0 / 136,1 | 0,95 / 1,05 | 6,47 / 6,11 | 6,26 / 5,17 |
| `SOAR=1 / CFG=2.0` | 0,2665 / +0,0275 | 21,99 / 21,34 | 114,9 / 101,8 | 151,5 / 132,0 | 0,44 / 0,41 | 5,37 / 5,61 | 5,71 / 4,74 |
| `SOAR=1 / CFG=3.5` | 0,2665 / +0,0276 | 22,01 / 21,86 | 116,2 / 104,2 | 154,4 / 136,4 | 0,91 / 0,95 | 5,43 / 6,42 | 6,24 / 5,18 |
| `SOAR=1 / CFG=5.0` | 0,2659 / +0,0275 | 21,87 / 21,64 | 114,4 / 102,8 | 148,3 / 130,0 | 0,92 / 1,00 | 5,16 / 6,15 | 5,71 / 4,52 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VQA, FVD, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador pesa 6,2 GB en disco, pero el modelo base MiniMax H3 sobre el que se aplica no esta cuantificado en la informacion proporcionada, por lo que no puede estimarse la VRAM total de inferencia.
- GPU recomendadas: no disponibles. Por el caracter audiovisual del modelo base, se espera que requiera GPU de datacenter (A100, H100 o similares) para video HD, pero no hay confirmacion en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles. La pipeline no esta declarada en los metadatos; el formato de pesos no se especifica, por lo que no es posible confirmar compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre adaptadores comparables para MiniMax H3 en la documentacion proporcionada. Se puede contrastar internamente con la version anterior `v14` del mismo adaptador (ver tabla de benchmarks), pero no con modelos externos.

## Limitaciones y advertencias

- El autor reconoce explicitamente un "downside": ligera desaturacion en los resultados, tras mas de 100k pasos efectivos de entrenamiento.
- El adaptador no es un modelo autonomo: requiere aplicarse sobre MiniMax H3, cuyas especificaciones, pipeline y requisitos no se detallan en el repositorio.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero el adaptador modifica el comportamiento generativo del modelo base y puede alterar resultados en distribuciones distintas a las de entrenamiento; no hay validacion independiente publicada.
- Sin informacion sobre sesgos, idiomas ni dominio de cobertura fuera de los datos de entrenamiento del autor.
- La evaluacion reportada en la model card ha sido realizada por el propio autor; no se han encontrado evaluaciones independientes.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se indica si el modelo base MiniMax H3 impone restricciones adicionales que deban respetarse en produccion.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No hay informacion sobre compatibilidad de versiones del modelo base ni sobre el formato de pesos, lo que supone un riesgo si el upstream MiniMax H3 actualiza sus checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/furproxy/h3video_distill_adapter
- Model card del adaptador (incluida en el repositorio): https://huggingface.co/furproxy/h3video_distill_adapter/blob/main/README.md

No se han encontrado en la busqueda web otros enlaces relevantes (papers, blogs, repositorios de codigo o demos) asociados a este adaptador.
