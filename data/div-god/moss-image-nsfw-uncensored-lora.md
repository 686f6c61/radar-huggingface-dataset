# DIV-GOD/Moss-image-nsfw-uncensored-lora

## Resumen

Moss-image-nsfw-uncensored-lora es un adaptador LoRA de generacion de imagen a partir de texto (text-to-image), publicado por el usuario DIV-GOD sobre el modelo base OpenMOSS-Team/MOSS-Image-SFT. Su proposito declarado en la model card es incorporar un estilo visual orientado a contenido para adultos sin censura, activado mediante el prompt de instancia "moss_xvstyle". Se distribuye en formato safetensors compatible con la libreria diffusers y el pipeline text-to-image.

El repositorio ocupa 27,6 GB y se publica con licencia apache-2.0. El modelo no aporta datos de arquitectura base (parametros, ventana de contexto, tipos de cuantizacion ni idiomas), por lo que buena parte de las especificaciones clave queda como no disponible. En el momento de la consulta el recurso registra 0 descargas y 0 "likes", y la propia model card lo marca como no apto para todas las audiencias (not-for-all-audiences).

Su relevancia actual es limitada fuera de su nicho: se trata de un adaptador de bajo rango para un modelo de difusion de imagen, de generacion muy reciente (creado y actualizado el 2026-12-30), sin benchmarks ni evaluaciones publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image; arquitectura del modelo base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen; no aplica ventana de texto de LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers, plantilla sd-lora) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se superponen a las capas del modelo base OpenMOSS-Team/MOSS-Image-SFT para modificar su comportamiento generativo sin reentrenar los pesos completos. La model card declara la relacion "adapter" respecto al modelo base y la etiqueta "template:sd-lora", lo que indica compatibilidad con flujos de entrenamiento e inferencia tipo Stable Diffusion LoRA en diffusers.

No se proporciona informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, el rango del LoRA, la tasa de aprendizaje, el numero de pasos ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables en un pipeline de difusion, pero no se documenta ningun esquema de preferencia). Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal. El unico parametro de uso documentado es el prompt de instancia "moss_xvstyle" y los archivos de muestra incluidos en el repo con escalas de LoRA de 0,8 y 0,9.

## Capacidades

- Generacion de imagenes fotorrealistas a partir de prompts de texto en ingles, segun los ejemplos de la model card.
- Condicionamiento de estilo mediante el token de activacion "moss_xvstyle".
- Generacion de contenido para adultos sin censura (NSFW), que es el objetivo declarado del adaptador.
- Ajuste de intensidad del efecto LoRA mediante escala (ejemplos con valores 0,8 y 0,9).
- Compatibilidad con el ecosistema diffusers para pipelines text-to-image.
- Soporte de tool calling / function calling: no disponible (no aplica a un adaptador de difusion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible; los prompts de ejemplo estan en ingles.
- Capacidad especial: no se documentan modos adicionales (vision, audio, thinking) mas alla de la generacion de imagen.

## Casos de uso

- Generacion de fotografia de estilo artistico para adultos: el adaptador aplica un estilo consistente mediante el token "moss_xvstyle", adecuado para proyectos de contenido para adultos con control de estilo.
- Prototipado de conceptos visuales en estudios de ilustracion para adultos: permite iterar variaciones de composicion y luz (los ejemplos muestran descripciones detalladas de iluminacion y encuadre) sin reentrenar el modelo base.
- Investigacion sobre sesgos y seguridad en modelos de difusion: el adaptador sirve como caso de estudio para evaluar como los LoRA pueden eludir filtros de contenido y que mecanismos de moderacion son necesarios.
- Evaluacion de tecnicas de cosido de LoRA (merging) en diffusers: al ser un adaptador pequeno sobre un base identificado, es util para probar escalas de LoRA (0,8, 0,9) y su impacto en fidelidad.
- Generacion de material de referencia para modelado o pintura digital en contextos de formacion artistica de adultos, usando prompts detallados de pose e iluminacion.
- Pruebas de pipelines de inferencia text-to-image en local: el formato safetensors y la libreria diffusers permiten integrarlo en flujos de prueba con modelos base compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 27,6 GB, pero ese tamano corresponde al conjunto de artefactos del adaptador y archivos de muestra, no a un requisito de inferencia documentado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: diffusers (libreria declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un adaptador de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada (mismo tamano, misma tarea o mismo modelo base). No disponible.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta marcado como not-for-all-audiences y genera material NSFW explicito; no es apto para entornos de produccion sin moderacion ni para usuarios menores de edad.
- Riesgo legal y de cumplimiento: la generacion de imagenes de contenido sexual explicito puede incumplir politicas de plataformas, legislacion sobre contenido para adultos o normativas de seguridad, y requiere verificacion de que todas las personas representadas son adultas.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero la responsabilidad sobre el contenido generado recae en el usuario; el modelo base OpenMOSS-Team/MOSS-Image-SFT tiene su propia licencia que debe respetarse.
- Sin evaluaciones: 0 descargas y 0 "likes" en el momento de la consulta, sin benchmarks ni revision por pares; la calidad y la estabilidad del adaptador no estan verificadas.
- Sesgos: no hay informacion sobre sesgos de generacion (demograficos, de genero o corporales) en la documentacion disponible.
- Alucinacion visual: como todo modelo de difusion, puede producir anatomias incorrectas o artefactos, especialmente en poses complejas.
- Sin datos de arquitectura ni de cuantizacion: no es posible estimar requisitos de VRAM ni rendimiento a partir de la informacion publicada.
- Idioma: los ejemplos estan en ingles; no hay evidencia de soporte para prompts en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/DIV-GOD/Moss-image-nsfw-uncensored-lora
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
