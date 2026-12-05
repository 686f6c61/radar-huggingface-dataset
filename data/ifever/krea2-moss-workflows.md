# ifever/krea2-moss-workflows

## Resumen

El repositorio `ifever/krea2-moss-workflows` no es un modelo de lenguaje ni un modelo generativo en sentido estricto, sino un paquete de artefactos para ComfyUI: dos flujos de trabajo completos (uno de generacion de imagen con doble muestreo y otro de edicion de imagen en cuatro modos) junto con todas las dependencias necesarias para reproducirlos. Incluye pesos de modelos de difusion, LoRA, codificadores de texto y VAE, organizados con una estructura de directorios que replica la carpeta `models/` de ComfyUI. El autor es el usuario de Hugging Face `ifever` y la licencia declarada es Apache 2.0.

El paquete esta orientado a la generacion y edicion de imagenes con los modelos Krea2 y MOSS, e incorpora un codificador de texto basado en Qwen (variantes de 9B y 4B) y dos VAE distintos (Flux2 VAE small y Qwen Image VAE). Su relevancia practica radica en que elimina el trabajo de buscar y emparejar pesos, LoRA y codificadores compatibles: el usuario descarga el repositorio y obtiene un entorno reproducible listo para cargar en ComfyUI.

El tamano del repositorio es de 20,1 GB, coherente con la inclusion de varios pesos de difusion en fp8/int8, siete LoRA y dos codificadores de texto. No se trata de un modelo entrenado por el autor, sino de una distribucion empaquetada de modelos de terceros con flujos de trabajo preconfigurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de pesos de difusion + codificadores de texto tipo transformer; no es un unico modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8_scaled, int8 (convrot) en los pesos incluidos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa pesos heterogeneos. Por un lado, dos modelos de difusion: `krea2_turbo_fp8_scaled.safetensors` (variante turbo de Krea2 en fp8 escalado) y `moss_image_sft_int8_convrot.safetensors` (MOSS afinado con SFT, cuantizado a int8 con rotacion de convolucion). Por otro, dos codificadores de texto: `qwen3.5_9b_int8_convrot.safetensors` y `qwen3vl_4b_fp8_scaled.safetensors`, el segundo con capacidad vision-lenguaje. Completan el paquete dos VAE (`flux2-vae_small` y `qwen_image_vae`) y siete LoRA orientados a realismo, edicion de identidad, estilo filmico, filtros MJ y fotografia de retrato.

No se proporciona informacion sobre el entrenamiento de estos pesos (numero de tokens, composicion del dataset, uso de RLHF/DPO) porque el autor no entrena modelos, solo los empaqueta. La innovacion del repositorio es la integracion: dos flujos JSON preconfigurados con semillas, prompts y pesos de LoRA ya ajustados, y una estructura de carpetas que coincide con la esperada por ComfyUI, lo que permite una descarga directa con `hf download` hacia `ComfyUI/models`.

## Capacidades

- Generacion de imagenes con doble muestreo (flujo `MOSS+Krea2 双采MJ风格.json`), con estilo preconfigurado y semilla fija.
- Edicion de imagen en cuatro modos (flujo `krea2-图像编辑-整合流.json`): edicion con dos imagenes, edicion con una imagen, outpainting (扩图) e inpainting/eliminacion local (局部重绘移除).
- Aplicacion de LoRA de estilo: realismo, identidad para edicion, estilo filmico, filtros de estilo MJ, fotografia de retrato.
- Codificacion de texto con Qwen 9B (int8) y Qwen3-VL 4B (fp8), este ultimo con entrada visual.
- Reproducibilidad mediante semillas y prompts archivados (`CHARACTER_PROMPTS.md` incluye la semilla 1350548722 y pesos de prompt).
- No se declaran capacidades de tool calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje conversacional.

## Casos de uso

- Generacion de retratos fotorrealistas: usar el flujo de doble muestreo con la LoRA `Krea2-realism_engine_v2` y la semilla documentada para obtener retratos consistentes de estilo fotografico.
- Edicion de identidad en produccion de contenido: el flujo de edicion con la LoRA `Krea2-编辑identity_edit_v1_2` permite mantener el rostro de un sujeto entre tomas, util para series de imagenes o material de marca.
- Outpainting de imagenes para adaptar formatos: el flujo de edicion incluye extension de lienzo, adecuado para reencuadrar ilustraciones a formatos de redes sociales o impresion.
- Inpainting y eliminacion de objetos: el modo de repintado local del flujo de edicion sirve para limpiar fondos o retirar elementos no deseados sin rehacer la imagen completa.
- Prototipado de estilos visuales: las LoRA de estilo filmico y filtros MJ permiten explorar variaciones de acabado sobre una misma composicion antes de fijar una direccion artistica.
- Reproduccion de resultados en entornos de investigacion: al incluir semillas, prompts y pesos exactos, el paquete permite replicar una generacion concreta en otra maquina con ComfyUI.
- Despliegue rapido en Colab: los comandos `hf download` documentados permiten montar el entorno completo en `/content/ComfyUI/models` sin busqueda manual de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, el repositorio pesa 20,1 GB y contiene pesos de difusion en fp8/int8 y codificadores de texto de 9B y 4B; la carga simultanea de difusion, codificadores y VAE puede requerir del orden de 16-24 GB de VRAM, aunque esta cifra no esta confirmada por el autor.
- GPU recomendadas: no disponible. Por el volumen de pesos, se espera que funcione en GPU de gama alta (A100, H100) y, con cuantizacion, en consumer de gama alta; sin datos oficiales.
- Compatibilidad con consumer GPU: no confirmada. El uso de fp8 e int8 sugiere que el autor busca reducir requisitos, pero no se especifica una GPU minima.
- Opciones de despliegue: ComfyUI (entorno objetivo, con estructura `models/` y flujos JSON). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | ifever/krea2-moss-workflows | Paquete de modelos sueltos en HF | Repositorio de workflows ComfyUI |
|---|---|---|---|
| Contenido | Pesos + LoRA + VAE + codificadores + flujos JSON | Solo pesos de un modelo | Solo archivos JSON de flujo |
| Reproducibilidad | Alta (semillas y prompts archivados) | Media | Baja sin pesos |
| Licencia | Apache 2.0 | Variable | Variable |
| Facilidad de despliegue | Alta (descarga directa a `models/`) | Media | Baja |
| Tamano | 20,1 GB | Variable | Pequeno |

No se dispone de datos de rendimiento para comparar con alternativas equivalentes; la comparacion anterior es estructural, no de calidad de generacion.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: los pesos pertenecen a terceros (Krea2, MOSS, Qwen, Flux2 VAE) y sus licencias originales pueden imponer condiciones adicionales al uso comercial, aunque el repositorio declare Apache 2.0.
- La licencia Apache 2.0 del repositorio no cubre necesariamente los pesos de terceros incluidos; conviene verificar la licencia de cada componente antes de uso comercial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma de los modelos subyacentes.
- Los flujos estan preconfigurados para un estilo concreto (semilla y prompts fijos); su uso fuera de ese estilo requiere ajuste manual.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.
- No se especifican requisitos minimos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en produccion.
- La fecha de creacion (2026-12-05) es posterior a la fecha actual de referencia habitual; conviene confirmar la vigencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ifever/krea2-moss-workflows
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
