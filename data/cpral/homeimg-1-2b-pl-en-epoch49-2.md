# cpral/HomeIMG-1.2B-PL-EN-epoch49.2

## Resumen

HomeIMG-1.2B-PL-EN-epoch49.2 es un generador de imagenes texto-a-imagen bilingue polaco-ingles desarrollado por el usuario cpral. El modelo combina un denoiser de arquitectura Diffusion Transformer (DiT) de 1,24 mil millones de parametros, un refiner de texto de 72,1 millones de parametros y un codificador de texto congelado denominado Poziomka-Baza. Emplea flow matching (rectified flow) en lugar de difusion clasica, lo que permite un muestreo mas directo con pasos de inferencia configurables.

Se trata de un ajuste fino (finetune) del modelo cpral/HomeIMG-1.2B-PL-EN-epoch49, entrenado sobre los conjuntos de datos FLUX-Reason-6M y una version con captions en polaco del mismo dataset. El resultado es un modelo especializado en generar imagenes de 1024 x 1024 pixeles a partir de prompts en polaco o en ingles, con soporte nativo para ambas lenguas.

Su relevancia radica en ser una propuesta de codigo abierto (Apache-2.0) para generacion de imagenes con enfasis en el polaco, un idioma poco representado en los grandes modelos de difusion comerciales. El modelo se distribuye en formato diffusers con pipeline personalizado (AuroraIMG2Pipeline) y requiere ejecucion con trust_remote_code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching / rectified flow; refiner de texto y codificador de texto congelado |
| Parametros totales | 1.246.802.432 (aproximadamente 1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | Polaco (pl) e ingles (en) |
| Licencia | Apache-2.0 para denoiser, refiner y codigo; Poziomka-Baza bajo openmdw-1.1 |
| Formato de pesos | safetensors (libreria diffusers, custom pipeline) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion basada en transformer (DiT) con formulacion de flow matching. El denoiser principal tiene 1,24B de parametros y trabaja junto a un refiner de texto de 72,1M de parametros y un codificador de texto congelado (Poziomka-Baza). El pipeline de inferencia se expone como AuroraIMG2Pipeline dentro de diffusers, lo que implica el uso de codigo personalizado y trust_remote_code.

El entrenamiento continuo el modelo base epoch49 durante 2048 actualizaciones con 576 imagenes por actualizacion, lo que supone 1.179.648 presentaciones de imagen. El presupuesto de tokens de imagen para resoluciones de 256, 512 y 1024 pixeles mantuvo una proporcion 1:1:4, con mayor peso en alta resolucion. En el muestreo de flow matching se tomo z ~ N(0,1), u = sigmoid(z) y t = s·u / (1 + (s−1)·u), con factores de desplazamiento s de 1,5, 3 y 6 segun resolucion; las medianas de t resultantes fueron 0,60, 0,75 y aproximadamente 0,857, de modo que las imagenes de mayor tamano recibian entradas con mas ruido. El alumno vio interpolaciones entre el latente limpio y ruido gaussiano, y solo en etapas posteriores de OPD se introdujeron estados generados por el propio alumno.

## Capacidades

- Generacion de imagenes texto-a-imagen a resoluciones de 256, 512 y 1024 pixeles, con configuracion de pasos de inferencia, guidance scale y time shift.
- Soporte bilingue de prompts en polaco e ingles.
- Generacion fotorrealista y de escenas descriptivas (por ejemplo, animales en entornos naturales), segun los ejemplos de la model card.
- Control de semilla para reproducibilidad mediante torch.Generator.
- Inferencia en GPU mediante diffusers con pipeline personalizado.
- Integracion en aplicacion movil Android a traves de Nightmare Mobile para HomeIMG.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones para medios en polaco: el modelo acepta prompts en polaco de forma nativa, lo que lo hace adecuado para redacciones, blogs y publicaciones que trabajan directamente en ese idioma sin traduccion intermedia.
- Creacion de material grafico para aplicaciones moviles: el proyecto Nightmare Mobile demuestra su uso en Android, por lo que sirve para generar imagenes bajo demanda en dispositivos o en backend para apps.
- Prototipado rapido de conceptos visuales: con 50 pasos, CFG 3 y time shift 6 se obtienen imagenes de 1024 x 1024 en un flujo estandar de diffusers, util para iterar sobre ideas de diseno.
- Generacion de fondos y escenas naturales: los ejemplos de la model card (por ejemplo, un zorro rojo en un bosque nevado al amanecer) indican buen desempeno en escenas fotograficas descriptivas para bancos de imagenes internos.
- Investigacion en flow matching: al documentar la distribucion de ruido y los factores de desplazamiento por resolucion, el modelo sirve como base reproducible para estudiar variantes de rectified flow.
- Ajuste fino especifico de dominio: su licencia Apache-2.0 y su tamano contenido (1,24B) permiten reentrenar o adaptar el modelo a estilos o productos concretos con recursos moderados.
- Educacion y demostraciones de difusion: el pipeline personalizado y el codigo de ejemplo facilitan su uso en cursos y talleres sobre modelos generativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1,24B de parametros en safetensors y generacion a 1024 px, se requiere una GPU con memoria suficiente para el denoiser, el refiner, el codificador de texto y los latentes de alta resolucion.
- GPU recomendadas: no disponibles en la informacion proporcionada; el ejemplo oficial usa `.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; el uso en Android a traves de Nightmare Mobile sugiere que existen vias de despliegue en hardware limitado, pero no se detallan requisitos.
- Opciones de despliegue: diffusers con DiffusionPipeline y custom_pipeline, trust_remote_code activado; aplicacion Android Nightmare Mobile para HomeIMG.
- Latencia y throughput: no disponibles; la configuracion de referencia es 50 pasos de inferencia, guidance scale 3,0 y time shift 6,0 a 1024 x 1024.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de texto-a-imagen, y no se dispone de datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre FLUX-Reason-6M y sus captions en polaco, puede heredar sesgos de ese dataset.
- Riesgo de alucinacion visual: como todo modelo generativo, puede producir imagenes plausibles pero incorrectas respecto al prompt, especialmente con descripciones complejas o poco frecuentes.
- Limitaciones de idioma: solo se declaran polaco e ingles; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: el denoiser, el refiner y el codigo son Apache-2.0, pero el codificador de texto Poziomka-Baza se distribuye bajo openmdw-1.1, cuyos terminos deben revisarse antes de un uso comercial.
- Dependencia de codigo personalizado: requiere trust_remote_code=True y un pipeline no estandar (AuroraIMG2Pipeline), lo que anade riesgo de seguridad y de compatibilidad con versiones futuras de diffusers.
- Madurez: el modelo tiene muy pocas descargas (86) y cero likes en el momento de la ficha, sin benchmarks publicados, por lo que su validacion en produccion es limitada.
- Resolucion: los ejemplos y la configuracion de referencia se centran en 1024 x 1024; no se documenta el comportamiento fuera de esas resoluciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49.2
- Modelo base: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch49
- Codificador de texto Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset FLUX-Reason-6M: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Aplicacion Android Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
- Licencia openmdw-1.1 (referenciada por el autor): https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
