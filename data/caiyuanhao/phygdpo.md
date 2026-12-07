# CaiYuanhao/PhyGDPO

## Resumen

PhyGDPO es un conjunto de modelos de generacion de video texto-a-video (text-to-video) desarrollado por CaiYuanhao, orientado a producir videos fisicamente coherentes. Se trata de un post-entrenamiento de los modelos Wan2.1 (1.3B y 14B) de Alibaba mediante el algoritmo PhyGDPO (Physics-Aware Groupwise Direct Preference Optimization), presentado en el articulo arXiv 2512.24551 y aceptado en ECCV 2026. El objetivo es corregir uno de los fallos mas persistentes de los generadores de video: la violacion de leyes fisicas como la gravedad, la conservacion del momento o la trayectoria de objetos en movimiento.

El modelo parte de la arquitectura de difusion de Wan2.1, un transformer de difusion para generacion de video, y aplica un ajuste fino con preferencias que penaliza resultados fisicamente implausibles. El repositorio incluye checkpoints derivados de Wan2.1-T2V-1.3B y Wan2.1-T2V-14B, ademas de adaptadores para variantes image-to-video (Wan2.2-Fast-TI2V-14B y LTX2.5-Fast-TI2V-22B).

Es relevante porque aborda la consistencia fisica con una tecnica de optimizacion de preferencias groupwise sobre modelos abiertos, un area donde los modelos cerrados (Sora 2, Veo 3.1) suelen llevar ventaja. El modelo esta publicado bajo licencia Apache 2.0 (con excepciones para los adaptadores LTX) y esta pensado para investigacion y generacion de video en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (basado en Wan2.1 T2V) |
| Parametros totales | 1.3B y 14B (dos variantes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (adaptadores LTX2.5 bajo LTX-2.x Community License) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

PhyGDPO se construye sobre Wan2.1, un modelo de difusion texto-a-video con arquitectura transformer. El post-entrenamiento aplica el algoritmo PhyGDPO, una variante de Direct Preference Optimization (DPO) de tipo groupwise que incorpora senales de coherencia fisica para alinear las generaciones con comportamientos realistas (caida de objetos, trayectorias parabolicas, impactos, etc.). El ajuste se realiza sobre datasets publicos, segun indica la model card.

El repositorio tambien incluye adaptadores para variantes image-to-video: Wan2.2-Fast-TI2V-14B (adaptadores del paso 8 para los expertos de alto y bajo ruido de WAMU v3) y LTX2.5-Fast-TI2V-22B (adaptador audio-video del paso 22). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF adicional; estos datos no estan disponibles.

## Capacidades

- Generacion de video a partir de descripciones textuales (text-to-video) con enfasis en coherencia fisica.
- Generacion image-to-video mediante los adaptadores Wan2.2-Fast-TI2V-14B y LTX2.5-Fast-TI2V-22B.
- Modelado de movimiento fisicamente plausible: caidas, saltos, trayectorias de proyectiles, impactos deportivos.
- Generacion de video con audio en la variante LTX2.5 (adaptador audio-video).
- Soporte de prompts en ingles.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusion de video).

## Casos de uso

- Produccion de video deportivo sintetico: generar clips de acciones como saltos, patadas o lanzamientos donde la trayectoria del balon y el movimiento corporal deben respetar la fisica, aprovechando el ajuste especifico del modelo en coherencia fisica.
- Previsualizacion de escenas para cine y animacion: crear borradores de planos con movimiento realista antes de la produccion final, reduciendo el numero de iteraciones manuales.
- Investigacion en generacion de video: servir como baseline abierto para estudiar alineacion con preferencias fisicas y comparar con modelos cerrados como Sora 2 o Veo 3.1.
- Simulacion educativa: generar material didactico de fenomenos fisicos (caida libre, colisiones) para clases o divulgacion.
- Generacion de contenido para redes sociales: clips cortos de acciones cotidianas o deportivas con movimiento creible a partir de texto.
- Prototipado en videojuegos: crear animaciones de referencia o cinemáticas preliminares con fisica plausible.
- Experimentacion con image-to-video: animar imagenes fijas manteniendo coherencia fisica usando los adaptadores TI2V incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye comparaciones cualitativas mediante GIFs frente a OpenAI Sora 2 y Google Veo 3.1 en escenarios deportivos y de movimiento, pero sin metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para la variante de 1.3B se puede inferir un consumo moderado apto para GPU de consumo; la variante de 14B requiere GPU de gama alta o profesional.
- GPU recomendadas: para 14B, A100/H100 o RTX 4090 con suficiente VRAM; para 1.3B, GPU consumer de gama media-alta.
- Cabe en GPU consumer: la variante 1.3B es la mas viable en consumer; la 14B depende de la cuantizacion (no documentada).
- Opciones de despliegue: libreria diffusers (segun tags del repositorio); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican a un modelo de difusion de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyGDPO (Wan2.1) | 1.3B / 14B | Text-to-video (difusion) | Coherencia fisica via DPO | Apache 2.0 | Hugging Face |
| Wan2.1-T2V | 1.3B / 14B | Text-to-video (difusion) | Generacion general | Apache 2.0 | Hugging Face |
| OpenAI Sora 2 | no disponible | Text-to-video | Generacion general | Propietaria | API cerrada |
| Google Veo 3.1 | no disponible | Text-to-video | Generacion general | Propietaria | API cerrada |

PhyGDPO se diferencia de Wan2.1 por el post-entrenamiento en coherencia fisica y de los modelos cerrados por su caracter abierto y licencia permisiva. No se dispone de comparativas cuantitativas oficiales.

## Limitaciones y advertencias

- Solo soporta prompts en ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion visual: puede generar movimientos fisicamente incorrectos en escenas complejas pese al ajuste.
- Sesgos: al entrenarse sobre datasets publicos, puede heredar sesgos de representacion de los mismos (no detallados).
- Restricciones de licencia: el nucleo es Apache 2.0, pero los adaptadores LTX2.5 estan sujetos a la LTX-2.x Community License, con condiciones especificas de uso comercial.
- Tamano del repositorio muy elevado (259.5 GB), lo que complica el despliegue y almacenamiento.
- No se documentan requisitos de hardware, cuantizaciones ni latencias, lo que dificulta la planificacion en produccion.
- Los resultados cualitativos de la model card no sustituyen a una evaluacion cuantitativa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/CaiYuanhao/PhyGDPO
- Dataset: https://huggingface.co/datasets/CaiYuanhao/PhyGDPO
- Demo online: https://huggingface.co/spaces/CaiYuanhao/PhyGDPO-Wan
- Paper arXiv: https://arxiv.org/abs/2512.24551
- Pagina del proyecto: https://caiyuanhao1998.github.io/project/PhyGDPO/
- Repositorio GitHub: https://github.com/caiyuanhao1998/Open-PhyGDPO
- Publicacion Meta AI: https://ai.meta.com/research/publications/phygdpo-physics-aware-groupwise-direct-preference-optimization-for-physically-consistent-text-to-video-generation/
- Modelo base Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
