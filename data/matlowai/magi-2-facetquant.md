# MATLOWAI/MAGI-2-FacetQuant

## Resumen

MAGI-2-FacetQuant es una distribucion cuantizada de forma no oficial del modelo de generacion de video a partir de texto MAGI-2, desarrollado originalmente por Sand AI. Publicada por el usuario MATLOWAI en Hugging Face el 1 de enero de 2027, la ficha corresponde a una compilacion en estado de trabajo en progreso (v0.1) que aplica la receta de cuantizacion posterior al entrenamiento FacetQuant sobre el contenedor EntroPack de Alissonerdx.

El objetivo de esta variante es reducir el espacio en disco del modelo base de 213 GB a entre 118 GB y 170 GB segun el corte elegido, manteniendo la calidad de imagen y audio en pruebas de 12 semillas. La variante destacada, Watermelon-E8-133GB, ocupa 133 GB y reproduce la calidad del ancla de 213 GB con 80 GB menos de almacenamiento.

La relevancia actual radica en que el modelo base MAGI-2 es un sistema text-to-video de gran tamano que no cabe en hardware de consumo; las versiones cuantizadas como FacetQuant acercan su despliegue a entornos con GPU de gran memoria. El repositorio pesa 1.369,9 GB en total porque agrupa todas las variantes de cuantizacion y los archivos de calibracion. El modelo no ha sido revisado ni respaldado por Sand AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base text-to-video de Sand AI; detalles de arquitectura no incluidos en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | E8 LDLQ (codigos de red E8 de QuIP# con redondeo block LDLQ), Λ16 de 16 dimensiones a tasa fija (2,28 bpw y 1,78 bpw), hibrido Λ16 + EntroPack; asignacion asimetrica de bits W_gate_up / W_down; contenedor magi2_entropack_v1 y entropack 3,0-3,4 bpw |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license (otra, con archivo LICENSE propio) |
| Formato de pesos | safetensors (contenedor EntroPack / magi2_entropack_v1) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base MAGI-2 (numero de capas, atencion, componentes de difusion o modulo de audio). Si se detalla el procedimiento de cuantizacion: FacetQuant es una receta de cuantizacion posterior al entrenamiento que combina los libros de codigos de red E8 y el redondeo block LDLQ de QuIP# (arXiv:2402.04396), una asignacion asimetrica de bits entre W_gate_up y W_down, calibracion del Hessiano con balanceo de modalidades audio y video, y una restauracion de ganancia de senal horneada en W_down.

Las variantes se diferencian por dos ejes: el metodo (E8 frente a Lambda16 de 16 dimensiones) y la modalidad a la que se ajusta la calibracion (imagen y sonido en Watermelon, solo imagen en Emerald). La variante Watermelon aplica un 30% de peso de Hessiano a los tokens de audio para corregir la escasez de tokens de audio del 0,5% presente en las compilaciones Emerald anteriores, con una ganancia horneada del +11%. Los tamaños en disco van de 118 GB a 170 GB segun la tasa de bits por peso y si se incluye la ganancia horneada. Todas las variantes comparten las 5.392 claves de tensor del contenedor magi2_entropack_v1, coincidiendo con la compilacion de 3,4 bits de Alissonerdx; el repositorio incluye tambien una compilacion hibrida experimental de 159 GB con 32 bits.

## Capacidades

- Generacion de video a partir de texto (pipeline text-to-video).
- Generacion de audio conjunta con el video: las variantes Watermelon estan calibradas para imagen y sonido.
- Generacion condicionada por imagen de referencia: la prueba de 12 semillas emplea un prompt de playa con un muelle de madera; las variantes Sapphire adoptan con frecuencia el encuadre de la foto de referencia.
- Evaluacion de coherencia temporal en 12 semillas (42-53): se miden giros limpios, coherencia del muelle y artefactos de bandas en el vestido.
- Metricas de calidad de audio: PQ media (6,594 en Watermelon), fizz en el rango de 6-16 kHz (-49,43 dB de media en el ancla) y HNR medio (10,56 dB en el ancla).
- Integracion con ComfyUI a traves del cargador MAGI-2-ComfyUI; las variantes E8 cargan en el cargador sin modificar.
- Soporte de voz de referencia (@Audio1): no probado en ninguna de estas compilaciones.
- Capacidades de tool calling, agentes, razonamiento o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de clips de video con audio sincronizado a partir de texto: Watermelon-E8-133GB produce la misma calidad de imagen y audio que el ancla de 213 GB con 80 GB menos, lo que reduce el almacenamiento y la memoria necesarios en pipelines de produccion de video.
- Prototipado de video generativo en ComfyUI: las variantes E8 se cargan en el cargador MAGI-2-ComfyUI sin modificaciones y el repositorio incluye un flujo de trabajo JSON de ejemplo (duelo R2V de 8 segundos, escena veneciana), util para demostraciones y pruebas de concepto.
- Investigacion sobre cuantizacion posterior al entrenamiento: el repositorio documenta la receta de 5 pasos en docs/METHOD.md y ofrece puntos de comparacion de 118-170 GB con metricas de 6 y 12 semillas, adecuado para reproducir o mejorar tecnicas de cuantizacion de modelos generativos.
- Integracion de audio en modelos text-to-video cuantizados: la variante Watermelon demuestra un ajuste por pesos de Hessiano con 30% de audio que reduce el fizz en el rango 6-16 kHz y cierra el 83% de la brecha de PQ frente al ancla; aplicable a equipos que necesiten equilibrar modalidades en la cuantizacion.
- Experimentacion con empaquetado de codigos de red: las variantes Sapphire Lambda16 (2,28 y 1,78 bpw) sirven para evaluar cuantizacion de 16 dimensiones en modelos de video de gran tamano, con coste de calidad documentado (4 de 6 giros limpios en 6 semillas).
- Seleccion de compromiso tamano/calidad en despliegues con memoria limitada: la tabla de corte (bits por peso, calibracion, ganancia) permite elegir entre 118 GB y 170 GB segun la memoria GPU disponible, con datos de 12 semillas para las variantes principales.

## Benchmarks y rendimiento

| Variante | Tamano | Semillas | Giros limpios | Muelle coherente | PQ de audio media | Notas |
|---|---:|---:|---:|---:|---:|---|
| Watermelon-E8-133GB | 133 GB | 12 | 12/12 | 12/12 | 6,594 | 0 bandas en vestido; +0,101 sobre Emerald-133GB en 8/12 semillas |
| Emerald-E8-133GB | 133 GB | 12 | 12/12 | 12/12 | 6,493 | Calibracion dominada por imagen (0,5% audio) |
| Emerald-E8-128GB | 128 GB | 12 | 12/12 | 11/12 | 6,393 | Rostro mas suave; peor PQ de audio de las builds de 12 semillas |
| Emerald-E8-149GB | 149 GB | 12 | 11/12 | 12/12 | 6,571 | 1 banda en vestido |
| Emerald-E8-170GB | 170 GB | 6 | 5/6 | no disponible | no disponible | Sin ganancia horneada |
| Emerald-E8-122GB | 122 GB | 12 | 11/12 | 9/12 | no disponible | Mayor ruido; limite donde empieza a caer la calidad E8 |
| Emerald-E8-149GB-raw | 149 GB | 6 | 4/6 | no disponible | no disponible | Sin restauracion de ganancia |
| Sapphire-L16-147GB | 147 GB | 6 | 4/6 | no disponible | no disponible | Adopta el encuadre descendente de la foto de referencia |
| Sapphire-L16-118GB | 118 GB | no disponible | no disponible | no disponible | no disponible | Banda blanca en el vestido en la semilla 42 |
| Hibrida lambda16 (experimental) | 159 GB | 1 | no disponible | no disponible | no disponible | Artefacto de fundido cruzado a mitad de clip |
| Ancla: Alissonerdx entropack_3.4b_sharded | 213 GB | 12 | 10/12 | 12/12 | 6,614 | Fizz medio -49,43 dB; HNR medio 10,56 dB |

Las diferencias de 1-2 semillas se consideran dentro del ruido de muestreo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench u otros) en la informacion disponible; los datos anteriores corresponden a evaluaciones internas del autor sobre un prompt de playa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en disco ocupan entre 118 GB (Sapphire-L16) y 170 GB (Emerald-E8), por lo que la VRAM necesaria sera igual o superior al tamano de la variante elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los pesos, requiere GPU de centro de datos (clase A100 de 80 GB en configuraciones multi-GPU o H100) y no cabe en GPU de consumo.
- Compatibilidad con GPU de consumo: no es viable con los tamanos de 118 GB-170 GB.
- Opciones de despliegue: cargador MAGI-2-ComfyUI (las variantes E8 cargan sin modificar); las variantes Lambda16 requieren un parche de cargador Triton de 16 dimensiones no publicado aun; vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota: el repositorio completo ocupa 1.369,9 GB; conviene descargar solo la carpeta de la variante deseada.

## Comparativa con modelos similares

| Modelo | Tamano | Metodo / contenedor | Semillas (giros limpios) | PQ de audio media | Licencia | Estado |
|---|---:|---|---|---:|---|---|
| MAGI-2-FacetQuant Watermelon-E8 | 133 GB | FacetQuant E8 LDLQ, 30% peso audio, +11% ganancia | 12 (12/12) | 6,594 | magi-model-community-license | v0.1, en progreso |
| MAGI-2-FacetQuant Emerald-E8-133GB | 133 GB | FacetQuant E8 LDLQ, calibracion imagen | 12 (12/12) | 6,493 | magi-model-community-license | v0.1 |
| Alissonerdx MAGI-2-ComfyUI entropack_3.4b_sharded | 213 GB | EntroPack 3,4 bits | 12 (10/12) | 6,614 | no disponible | Referencia |
| sand-ai/MAGI-2 (base) | no disponible | Original sin cuantizar | no disponible | no disponible | no disponible | Base oficial |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros modelos text-to-video con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Compilaciones en progreso (v0.1): los archivos pueden cambiar o ser sustituidos mientras continua el ajuste de audio; no deben usarse como version estable.
- Las variantes Emerald y Watermelon E8 no se han probado en una instalacion limpia desde cero; solo se han cargado en un entorno MAGI-2-ComfyUI ya existente.
- Las variantes Lambda16 (Sapphire e hibrida) no cargan en el ComfyUI estandar: requieren un parche de cargador Triton de 16 dimensiones aun no publicado.
- Ninguna compilacion se ha probado con voz de referencia (@Audio1); el ajuste de audio adicional esta previsto para la v0.2.
- Datos de evaluacion limitados: la prueba principal usa un unico prompt de playa y 12 semillas (6 en algunas variantes), lo que no captura el rendimiento general del modelo.
- Efectos de cuantizacion documentados: mayor ruido en las variantes de menor tasa de bits (122 GB), rostro mas suave en Emerald-128GB, bandas en el vestido (semilla 42 en Sapphire-L16-118GB) y artefacto de fundido cruzado en la variante hibrida.
- Las variantes Sapphire adoptan con frecuencia el encuadre de la imagen de referencia, alterando la composicion pedida en el prompt.
- Licencia magi-model-community-license (no estandar): sus terminos, incluido el uso comercial, no estan detallados en la informacion proporcionada; debe revisarse el archivo LICENSE del repositorio.
- Exclusion de responsabilidad: no es una publicacion oficial de Sand AI, que no ha revisado ni respaldado esta derivada.
- Documentacion en ingles en la model card; no se listan idiomas soportados.
- Riesgo de alucinacion y sesgos: no se dispone de evaluaciones especificas en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MATLOWAI/MAGI-2-FacetQuant
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- Contenedor y cargador de Alissonerdx: https://huggingface.co/Alissonerdx/MAGI-2-ComfyUI
- Paper de QuIP# (arXiv:2402.04396): https://arxiv.org/abs/2402.04396
- Receta del metodo: docs/METHOD.md dentro del repositorio
- Ejemplo de flujo ComfyUI: examples/venetian_duel/README.md dentro del repositorio
