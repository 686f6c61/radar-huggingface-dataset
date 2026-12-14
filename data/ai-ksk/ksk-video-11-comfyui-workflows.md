# AI-KSK/ksk-video-11-comfyui-workflows

## Resumen

AI-KSK/ksk-video-11-comfyui-workflows no es un modelo de IA, sino un repositorio de documentación publicado por el autor AI-KSK que recoge las notas del episodio 11 de su serie sobre generación de vídeo con ComfyUI. El episodio se titula "FusionX Phantom plus VACE: eight-step reference fidelity with pose guidance" y documenta una prueba de extremo a extremo de un flujo de trabajo de vídeo generativo construido con modelos de terceros (FusionX Phantom y VACE) y nodos personalizados de ComfyUI.

El repositorio no redistribuye pesos de modelos ni grafos de ComfyUI ejecutables: su contenido se limita a notas, enlaces y fotogramas fijos del episodio. Por tanto, no aplican las métricas habituales de una ficha de modelo (parámetros, contexto, benchmarks) y la mayoría de campos técnicos figuran como "no disponible". Su relevancia radica como registro reproducible de un pipeline concreto de vídeo con guiado por pose y fidelidad de referencia en ocho pasos, útil para quienes siguen la serie o intentan reconstruir el flujo en su propia instancia de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentación, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por AI-KSK. El repositorio documenta el uso de modelos abiertos de terceros (FusionX Phantom y VACE) junto con nodos personalizados de ComfyUI, sin reclamar autoría sobre ellos ni redistribuir sus pesos. El autor indica explícitamente que no ha entrenado estos modelos y que el contenido propio del repositorio es únicamente el registro del episodio: pila utilizada, cableado del pipeline y puntos de fallo encontrados.

El flujo descrito en el título apunta a un pipeline de generación de vídeo con fidelidad de referencia y guiado por pose ejecutado en ocho pasos. No se proporcionan detalles sobre datos de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones arquitectónicas propias, ya que el repositorio no entrena ni modifica modelos.

## Capacidades

- Documentación de un flujo de trabajo de vídeo generativo en ComfyUI con guiado por pose y fidelidad de referencia.
- Registro de la configuración efectivamente ejecutada (checkpoints, node packs y ajustes mostrados en el walkthrough).
- Publicación de notas, enlaces y fotogramas fijos del episodio.
- Contenido en inglés y chino (notas y walkthrough en Bilibili).
- Anclas legibles por máquina en `episode.json` (vídeo, companion en DEV.to, serie).
- No incluye grafo ejecutable, entradas/salidas declaradas ni pesos de modelos.
- No es un modelo de lenguaje: no ofrece generación de texto, código, tool calling ni razonamiento multi-paso.

## Casos de uso

- Reconstrucción del pipeline en ComfyUI: un desarrollador que quiera reproducir el flujo "FusionX Phantom + VACE" puede seguir el walkthrough y las notas del repositorio para montar los nodos en su propia instancia, ajustando rutas de modelos y versiones de nodos.
- Estudio de fallos y límites del stack: el repositorio conserva los puntos donde el pipeline dejó de funcionar, lo que sirve como referencia para anticipar problemas similares al montar flujos de vídeo con guiado por pose.
- Comparación de resultados visuales: los fotogramas fijos publicados permiten evaluar cualitativamente la fidelidad de referencia del episodio sin necesidad de ejecutar el pipeline.
- Documentación de series técnicas: el formato de notas + `episode.json` + enlaces a vídeo y companion en DEV.to puede reutilizarse como plantilla para documentar otros episodios de la serie AI-KSK.
- Formación y divulgación: el material sirve para explicar cómo se combinan modelos de vídeo abiertos con nodos personalizados de ComfyUI en un caso real, incluyendo las dependencias de hardware y versión.
- Punto de partida para experimentos propios: quien trabaje en generación de vídeo con control de pose puede usar la configuración documentada como base y sustituir checkpoints o nodos según sus necesidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio indica explícitamente que no publica mediciones de tiempo de ejecución ("wall-clock benchmark") porque el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload, y un número sin esos parámetros sería engañoso.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica requisitos de memoria ni pesos, ya que no redistribuye modelos.
- GPU recomendadas: no disponible. El autor señala que cualquier resultado mostrado en el walkthrough depende del hardware y de las versiones empleadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no se documentan alternativas como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de repositorio.
- Latencia y throughput: no disponible; el autor descarta publicar cifras sin parámetros de contexto (GPU, resolución, pasos, offload).

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no existe una categoría comparable de "repositorios de notas de episodios" con la que establecer una comparativa técnica significativa. Los modelos mencionados en el flujo (FusionX Phantom y VACE) son releases de terceros con sus propias fichas y licencias, pero el repositorio no aporta datos comparativos sobre ellos.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni desplegarse como tal; contiene documentación y fotogramas, no pesos ni grafos ejecutables.
- No se distribuye ningún grafo de ComfyUI, por lo que la página no puede ejecutarse ni compararse directamente con una instalación local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de modelos y nodos; el autor recomienda tratar la deriva de versiones como explicación por defecto ante comportamientos distintos.
- Las direcciones de vídeo, drive y espejos se mantienen de forma dinámica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- Los modelos y herramientas discutidos son releases de terceros bajo sus propios términos; el repositorio no redistribuye pesos ni reclama autoría sobre ellos.
- La licencia Apache-2.0 cubre únicamente el contenido propio del repositorio (notas y fotogramas), no los modelos de terceros referenciados.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgación de comisión; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay información sobre sesgos, alucinación o restricciones de uso comercial más allá de la licencia Apache-2.0 del contenido propio.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-11-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1LTM2ZFEQ7/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=IQCbKCSK6zo
- Companion escrito en DEV.to: https://dev.to/ai-ksk/fusionx-phantom-plus-vace-eight-step-reference-fidelity-with-pose-guidance-4c3n
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
