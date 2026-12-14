# AI-KSK/ksk-video-317-comfyui-workflows

## Resumen

Este repositorio no contiene un modelo de IA, sino la documentación escrita del episodio 317 de la serie AI-KSK, titulado "ComfyStreamerH3: Near-Real-Time MiniMax H3 Video on a Single 5090 (4-Step VSA)". Se trata de un registro de notas y fotogramas estáticos que acompañan a un tutorial en vídeo sobre cómo montar un pipeline de generación de vídeo con MiniMax H3 en ComfyUI sobre una única GPU RTX 5090, utilizando una configuración de 4 pasos con VSA (atención dispersa variable, presumiblemente).

El repositorio no distribuye pesos de modelos, grafos de ComfyUI ejecutables ni código de inferencia. Su contenido se limita a `README.md` y `episode.json` (anclas legibles por máquina con enlaces al vídeo, al artículo complementario en DEV.to y a la serie). El autor declara explícitamente que no ha entrenado los modelos subyacentes, no redistribuye sus pesos y no reclama autoría sobre ellos; lo que aporta es el registro del stack utilizado, el cableado del pipeline y los puntos donde falló.

Es relevante como material de referencia para quienes intentan reproducir un flujo de vídeo casi en tiempo real con MiniMax H3 en hardware de consumo, pero no debe confundirse con un modelo descargable ni con un paquete de workflows listo para ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de documentación, no de modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (idiomas de la documentación) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene un modelo entrenado ni pesos. La model card describe un episodio de una serie de tutoriales en el que se ejecuta un brief fijo sobre un stack abierto de vídeo e imagen (ComfyUI y nodos personalizados de terceros), con MiniMax H3 como modelo de vídeo de referencia y una configuración de 4 pasos con VSA sobre una RTX 5090.

El autor indica que no entrenó los modelos, no redistribuye sus pesos y no reclama autoría. Tampoco se publican detalles de dataset, tokens de entrenamiento, RLHF/DPO ni innovaciones técnicas propias. La única innovación mencionada en el título es la configuración "4-Step VSA" aplicada a MiniMax H3, pero no se documentan sus detalles técnicos en el repositorio.

## Capacidades

- El repositorio no implementa capacidades de inferencia propias; documenta un flujo de generación de vídeo con MiniMax H3 en ComfyUI.
- Registro del brief ejecutado, del stack nombrado en el título y de los puntos de fallo encontrados.
- Publicación de notas, enlaces y fotogramas estáticos redistribuibles.
- No incluye grafo de ComfyUI ejecutable ni nodos personalizados empaquetados.
- No incluye soporte de tool calling, agentes, visión ni audio como capacidades del repositorio.
- Documentación bilingüe en inglés y chino (el tutorial en vídeo está disponible en Bilibili y YouTube).

## Casos de uso

- Reproducción de un pipeline de vídeo casi en tiempo real: sirve como guía escrita para reconstruir en una instancia propia de ComfyUI el flujo mostrado en el vídeo, ajustando rutas de modelos y versiones de nodos.
- Estudio de fallos en stacks de vídeo generativo: los "known issues" documentados actúan como atajos para diagnosticar problemas de deriva de versiones, dependencias de hardware y enlaces caídos.
- Referencia para despliegues en GPU de consumo: el episodio se centra en ejecutar MiniMax H3 en una única RTX 5090 con 4 pasos y VSA, lo que resulta útil para quienes planifican inferencia local de vídeo.
- Formación y divulgación técnica: el repositorio acompaña a un tutorial en vídeo (Bilibili y YouTube) y a un artículo en DEV.to, útil como material didáctico sobre ComfyUI y nodos personalizados.
- Comparación de configuraciones de inferencia: al conservar el brief original y los ajustes, permite contrastar resultados entre distintas versiones de ComfyUI, checkpoints y packs de nodos.
- Punto de partida para auditoría de reproducibilidad: al no incluir grafo ejecutable, obliga a reconstruir el pipeline paso a paso, lo que puede servir para validar supuestos sobre el stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ningún benchmark de tiempo de reloj, porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- GPU de referencia en el episodio: una única RTX 5090.
- VRAM estimada para inferencia: no disponible (no se publican cifras).
- GPU recomendadas: RTX 5090 según el título del episodio; no se documentan alternativas.
- Compatibilidad con GPU de consumo: el episodio se plantea sobre una GPU de consumo de gama alta (RTX 5090), pero no se detallan requisitos mínimos.
- Opciones de despliegue: ComfyUI con nodos personalizados de terceros, según el walkthrough; no se especifican versiones concretas.
- Latencia y throughput estimados: no disponible; el título menciona "near-real-time" con 4 pasos y VSA, pero no se aportan medidas.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se ofrecen comparativas con alternativas. Como referencia contextual, el stack mencionado se apoya en MiniMax H3 (modelo de vídeo de terceros) y ComfyUI, pero no se comparan parámetros, contexto, rendimiento ni licencias de esos componentes en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un grafo de ComfyUI ejecutable; no puede ejecutarse ni compararse directamente con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI, checkpoints y nodos personalizados; la deriva de versiones es la explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, discos y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- No se redistribuyen pesos de MiniMax H3 ni de otros modelos de terceros; cada uno se rige por sus propios términos.
- La licencia Apache-2.0 del repositorio cubre únicamente las notas y los fotogramas estáticos aportados por AI-KSK.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación explícita de comisión; conviene tenerlo en cuenta al evaluar el material.
- No se publican benchmarks ni medidas de rendimiento reproducibles.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma del modelo subyacente, porque el repositorio no es un modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-317-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV12MPZ6AEB4/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=5sJvlKqFOAk
- Artículo complementario en DEV.to: https://dev.to/ai-ksk/comfystreamerh3-near-real-time-minimax-h3-video-on-a-single-5090-4-step-vsa-5n
- Plataforma 88API (enlace de afiliado declarado en la model card): https://88api.ai/sign-up?aff=usx3
