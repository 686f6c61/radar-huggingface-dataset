# AtelierDarren/MAGI-2-on-a-normal-PC

## Resumen

MAGI-2 on a normal PC es un repositorio de Hugging Face publicado por AtelierDarren que no contiene pesos de modelo, sino los archivos auxiliares de un tutorial de YouTube para ejecutar MAGI-2 en equipos de consumo mediante ComfyUI. Incluye un flujo de trabajo en JSON, un fichero de texto con instrucciones para agentes de programación (Codex o Claude Code) y un parche para vídeos de alta resolución. El repositorio apunta a Alissonerdx/MAGI-2-ComfyUI para descargar los pesos y a alisson-anjos/MAGI-2-ComfyUI para los nodos personalizados.

MAGI-2 es un modelo de generación de vídeo (según se deduce de las referencias a vídeos de 1080p y al uso de un LoRA de aceleración con 4-6 pasos). El interés del repositorio radica en que documenta una configuración de bajo consumo de VRAM probada en una RTX 5090 de 32 GB con 64 GB de RAM y el modelo cuantizado a 2 bits, lo que lo hace relevante para quienes quieren probar generación de vídeo local sin infraestructura de centro de datos.

No se dispone de información sobre arquitectura, número de parámetros, longitud de contexto ni datos de entrenamiento de MAGI-2 en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (mencionado como "the 2-bit model" en el entorno probado) |
| Idiomas soportados | no disponible |
| Licencia | Gratuito para uso personal y no comercial; para trabajo remunerado, consultar la licencia de MAGI-2 |
| Formato de pesos | no disponible (los pesos no están en este repositorio) |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura de MAGI-2, el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. La model card del repositorio se limita a describir los archivos de flujo de trabajo y el procedimiento de instalación.

El único detalle técnico indirecto es la existencia de un LoRA de aceleración cuyo nombre incluye "4-6step", que el autor recomienda usar con 8 pasos, o con 6 si se prioriza la velocidad, y desaconseja usar con 4 pasos. También se menciona un parche denominado "Atelier-Darren-MAGI2-Big-Video-Fix" que se instala como nodo personalizado en `ComfyUI/custom_nodes` y que, al ejecutar un vídeo, imprime `[BIGMEM] ready` en la consola; está pensado para vídeos grandes como 1080p.

## Capacidades

- Generación de vídeo en local mediante ComfyUI, con soporte para vídeos de alta resolución (1080p) mediante el parche Big Video Fix.
- Ejecución en GPU de consumo gracias al modelo cuantizado a 2 bits y a un LoRA de aceleración por destilación de pasos.
- Integración con flujos de trabajo de ComfyUI mediante un JSON arrastrable.
- Instalación asistida por agentes de programación: el repositorio incluye un fichero de texto pensado para pegarse en Codex o Claude Code y automatizar la instalación manual.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües ni otras modalidades.

## Casos de uso

- Generación de vídeo local en equipos de consumo: el flujo JSON y el modelo de 2 bits permiten ejecutar MAGI-2 en una RTX 5090 de 32 GB con 64 GB de RAM, según la configuración probada por el autor.
- Prototipado rápido de clips de vídeo con el LoRA de aceleración a 8 pasos (o 6 para mayor velocidad), reduciendo el coste computacional frente a la inferencia sin destilación.
- Producción de vídeo en 1080p mediante el parche Big Video Fix, que se instala como nodo personalizado en ComfyUI y se activa al ejecutar un vídeo MAGI-2.
- Automatización de la instalación en entornos de desarrollo: pegar el fichero `Prompt-for-Codex-or-Claude-Code.txt` en Codex o Claude Code para que el agente configure nodos y dependencias.
- Flujos de trabajo reproducibles en ComfyUI: el JSON permite compartir y versionar una configuración concreta de memoria, prompt y tamaño de vídeo.
- Evaluación de modelos de vídeo open source sin infraestructura dedicada: útil para investigadores que quieren medir calidad y latencia en hardware de gama alta de consumo antes de escalar a GPU de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el autor probó la configuración con una RTX 5090 de 32 GB usando el modelo cuantizado a 2 bits; no se indica la VRAM mínima ni el consumo exacto.
- RAM del sistema: 64 GB en el entorno probado.
- GPU recomendadas: RTX 5090 (32 GB) es la única GPU confirmada. No se dispone de datos para A100, H100, RTX 4090 u otras.
- Compatibilidad con GPU de consumo: sí, al menos en RTX 5090 con el modelo de 2 bits; no se confirma para GPUs con menos VRAM.
- Sistema operativo y software: Windows, ComfyUI 0.47.0, nodos MAGI-2 del 29 de diciembre de 2026.
- Opciones de despliegue: ComfyUI con los nodos de alisson-anjos/MAGI-2-ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda 8 pasos con el LoRA de aceleración (6 para mayor velocidad) y desaconseja 4 pasos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos de generación de vídeo ni métricas comparativas.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo; hay que descargarlos de Alissonerdx/MAGI-2-ComfyUI.
- La licencia de MAGI-2 es gratuita solo para uso personal y no comercial; para trabajo remunerado debe verificarse la licencia antes de usarlo.
- Los nodos de ComfyUI cambian con frecuencia; versiones más recientes pueden comportarse de forma distinta a la configuración probada (nodos del 29 de diciembre de 2026).
- El autor indica que comparte el material "tal cual" y que se usa bajo responsabilidad propia, sin garantías.
- El LoRA de aceleración no debe usarse con 4 pasos pese a incluir "4-6step" en el nombre.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de idioma ni otros caveats de producción, ya que la model card no los documenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtelierDarren/MAGI-2-on-a-normal-PC
- Pesos del modelo: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Nodos de ComfyUI: https://github.com/alisson-anjos/MAGI-2-ComfyUI
- Tutorial en YouTube: mencionado en la model card ("my YouTube tutorial, by Atelier Darren"), sin URL directa disponible.
