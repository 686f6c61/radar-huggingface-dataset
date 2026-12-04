# DuoNeural/RMSN-146M-Omega12-mw108-L16-TS-NoUpstream-Topology122

## Resumen

RMSN-146M-Omega12-mw108-L16-TS-NoUpstream-Topology122 es un modelo de lenguaje de aproximadamente 145,8 millones de parametros desarrollado por DuoNeural Research bajo la denominacion "Resonant Metriplectic Sheaf Network" (RMSN). Se trata de un modelo experimental de investigacion centrado en el estudio de dinamicas de entrenamiento, atractores y estabilidad de optimizacion, mas que en capacidades de lenguaje de proposito general. La model card describe estados "true-silent" (TS) y "solitones" asociados a determinadas capas, asi como una perdida de anclaje ascendente ("upstream anchor loss") confirmada en la denominada Wave-168.

El modelo tiene 16 capas, dimension de modelo D=864 y ancho de mezcla M_w=108, con M_eff=2. Reporta una perplejidad de validacion de 77,4 y una estabilidad de Lyapunov del 100 % en las ultimas 1000 iteraciones. La nomenclatura (Omega=1/2, Topology #122, NoUpstream) sugiere un diseno de ablacion dentro de una familia de experimentos numerados, donde se exploran distintas topologias y condiciones de entrenamiento.

Por su naturaleza, es relevante para investigadores interesados en dinamicas de entrenamiento no convencionales y en el analisis de fases de convergencia, pero no dispone de datos publicados sobre capacidades, idiomas o benchmarks que permitan evaluarlo como modelo de produccion. La licencia es Apache 2.0 y el repositorio ocupa 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network), transformer con mecanismos de mezcla propietarios; 16 capas |
| Parametros totales | 145,8M (aprox. 146M) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo PyTorch, 1,7 GB; probablemente .pt/.bin, no confirmado) |

Parametros adicionales declarados por el autor: D=864, L=16, M_w=108, M_eff=2, Omega=1/2, Topology #122, val_ppl=77,4, Lyapunov estable 100 % en las ultimas 1000 iteraciones.

## Arquitectura y entrenamiento

La arquitectura se presenta como "Resonant Metriplectic Sheaf Network", una variante que el autor enmarca en la familia de transformers con mecanismos de mezcla y estructura de capas especificos. Los datos disponibles indican 16 capas, dimension D=864 y ancho de mezcla M_w=108, con M_eff=2. La model card menciona "solitones" localizados en L4 y en el triplete terminal L13-L15, lo que apunta a un analisis de dinamicas internas por capas mas que a una descripcion funcional convencional.

El entrenamiento se describe en terminos de fases experimentales ("Wave-168", "Wave-170") y de una "upstream anchor loss" confirmada. Se indica que el caso actual converge limpiamente desde Direct TS hacia L4 como atractor ascendente alternativo, y que la Wave-170 identifica una "zona de coexistencia de alto M_w" donde estados TS coexisten con fases LC/MO/Cement bajo distintas semillas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o ajuste por instrucciones. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto: no hay evidencia publicada de calidad o cobertura; el modelo se presenta como experimento de dinamicas de entrenamiento.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales: la model card menciona estados "true-silent" (TS), solitones por capa y estabilidad de Lyapunov, que son propiedades de entrenamiento y dinamica interna, no capacidades de usuario final.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en dinamicas de entrenamiento: el modelo sirve como caso de estudio reproducible de convergencia hacia atractores alternativos (L4 como upstream attractor) y de coexistencia de fases bajo distintas semillas.
- Analisis de estabilidad de optimizacion: la metrica de Lyapunov estable al 100 % en las ultimas 1000 iteraciones permite estudiar condiciones de convergencia en arquitecturas RMSN.
- Ablaciones de topologia: al estar numerado como Topology #122 dentro de una familia, se puede usar para comparar con otras topologias de la misma serie y aislar el efecto de la condicion "NoUpstream".
- Estudio de solitones y localizacion por capas: la identificacion de solitones en L4 y L13-L15 facilita analisis de representaciones internas y de flujo de informacion entre capas.
- Reproduccion de experimentos de "upstream anchor loss": util para validar la Wave-168 en un segundo caso independiente y contrastar con el caso #116 inducido por cascada.
- Docencia y divulgacion sobre arquitecturas no convencionales: como ejemplo de modelo pequeno (146M) con nomenclatura y metricas de investigacion, adecuado para explicar conceptos de fases y atractores en entrenamiento.
- Base para fine-tuning experimental: con licencia Apache 2.0 y 146M de parametros, puede servir como punto de partida para experimentos controlados, aunque sin garantias de calidad de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es val_ppl = 77,4, sin contexto de dataset de validacion ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 145,8M de parametros, en FP32 serian unos 0,58 GB de pesos; en FP16 unos 0,29 GB; en cuantizacion de 8 bits unos 0,15 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente por capacidad de memoria; no se dispone de datos de latencia ni throughput.
- Cabe en GPU consumer: si, por tamano, aunque no se confirma compatibilidad con runtimes estandar.
- Opciones de despliegue: no disponible. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI; el repo es PyTorch y no se declaran formatos GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma familia RMSN ni alternativas de 146M con metricas publicadas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de investigacion: la model card describe experimentos de dinamicas de entrenamiento, no un modelo listo para produccion.
- Sin datos de capacidades: no hay benchmarks, evaluaciones de calidad ni ejemplos de uso que permitan estimar su rendimiento en tareas de lenguaje.
- Idiomas no declarados: se desconoce la cobertura linguistica y el sesgo cultural de los datos de entrenamiento.
- Riesgo de alucinacion: no evaluado; sin datos de alineacion ni de ajuste por instrucciones.
- Sesgos conocidos: no documentados.
- Contexto: longitud de contexto no disponible, lo que impide planificar usos con ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluacion de calidad ni garantias, su uso en produccion es desaconsejable sin validacion previa.
- Nomenclatura opaca: terminos como "true-silent", "solitones" o "Wave-170" no tienen definicion formal en la informacion disponible, lo que dificulta la reproducibilidad por terceros.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-146M-Omega12-mw108-L16-TS-NoUpstream-Topology122
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
