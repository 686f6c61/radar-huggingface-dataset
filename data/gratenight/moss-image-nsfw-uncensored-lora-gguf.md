# gratenight/Moss-image-nsfw-uncensored-lora-GGUF

## Resumen

MOSS-image-nsfw-uncensored-lora-GGUF es un adaptador LoRA de generacion de imagenes en formato GGUF, derivado de los adaptadores de fotografia para adultos de axiomofmind/Moss-image-nsfw-uncensored-lora y distribuido por el usuario gratenight. Se aplica en tiempo de inferencia sobre el modelo base axiomofmind/Moss-Image-SFT-GGUF, un transformer de difusion de la familia Moss-Image, sin necesidad de fusionar el adaptador con cada cuantizacion del modelo base.

El repositorio contiene unicamente el adaptador LoRA (504 tensores en F16, unos 70,9 MiB por fichero) y no incluye el transformer de difusion, el codificador de texto Qwen3.5-9B, el tokenizador ni el VAE, que deben obtenerse por separado. Incluye dos checkpoints: uno entrenado durante 2000 pasos sobre 221 imagenes y otro denominado Alternative-1750, entrenado durante 1750 pasos sobre 130 imagenes, que corresponde al adaptador por defecto actual del repositorio de origen.

Es relevante porque permite ajustar la fuerza del estilo mediante la etiqueta `lora:` de stable-diffusion.cpp a partir de cuantizaciones GGUF del modelo base (Q8_0 validada, Q4_K_S compatible por arquitectura), lo que facilita el uso en hardware con memoria limitada. La licencia declarada es Apache 2.0, pero el contenido es explicitamente para adultos y el repositorio esta marcado como not-for-all-audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 16) sobre transformer de difusion Moss-Image |
| Parametros totales | No disponible como recuento de parametros; el adaptador contiene 504 tensores LoRA en F16 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | F16 (adaptador GGUF); el modelo base admite cuantizaciones GGUF como Q8_0 y Q4_K_S |
| Idiomas soportados | No disponibles; las instrucciones de ejemplo estan en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); el modelo base en safetensors/GGUF |

Datos adicionales del repositorio: tamano del repo 0,2 GB; ficheros `MOSS-Image-NSFW-Uncensored-LoRA-F16.gguf` y `MOSS-Image-NSFW-Uncensored-LoRA-Alternative-1750-F16.gguf`, ambos de 70,9 MiB con 504 tensores F16 y SHA-256 publicado en la model card; frase de activacion `moss_xvstyle`, que debe colocarse al inicio del prompt.

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 pensado para inyectarse en tiempo de ejecucion en el transformer de difusion Moss-Image, concretamente en las capas objetivo para las que fue entrenado (los 504 tensores se aplican completos, segun la validacion reportada por stable-diffusion.cpp). El modelo base es un transformer de difusion que genera imagenes a partir de prompts procesados por un codificador de texto Qwen3.5-9B, con VAE compatible con MOSS / FLUX.2 y muestreo por flujo (flow match, con flow shift configurable).

No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni el proceso de ajuste del adaptador (por ejemplo, si se empleo LoRA clasico o alguna variante, ni la resolucion de entrenamiento). La model card si indica el origen de los dos checkpoints del adaptador: el original se entreno durante 2000 pasos sobre 221 imagenes y el Alternative durante 1750 pasos sobre 130 imagenes (ejecucion focalizada). La validacion controlada se realizo con `MOSS-Image-SFT-Q8_0.gguf`, siete prompts explicitos para adultos, resolucion 1024x1024, 30 pasos, CFG 3, muestreo Euler/discrete, flow shift 5 y semilla 42.

## Capacidades

- Generacion de imagenes text-to-image en resolucion 1024x1024 (configuracion validada), mediante el modelo base Moss-Image.
- Aplicacion de un estilo de fotografia para adultos sin censura mediante el trigger `moss_xvstyle` al inicio del prompt.
- Fuerza del adaptador ajustable en inferencia mediante la etiqueta `lora:...:escala` de stable-diffusion.cpp (0,7 recomendado para el checkpoint original; 0,7 a 0,9 para el Alternative, con 0,8 como punto de partida).
- Compatible con cuantizaciones GGUF del modelo base (Q8_0 validada; Q4_K_S usa la misma arquitectura y objetivos LoRA).
- Aplicacion en tiempo de ejecucion (`--lora-apply-mode at_runtime`) sin crear modelos fusionados por cada cuantizacion o escala.
- No ofrece tool calling, agentes, capacidades multilingues declaradas ni modos de razonamiento: el producto es un adaptador de difusion.

## Casos de uso

- Generacion de fotografia editorial para adultos en 1024x1024: el adaptador reproduce el estilo aprendido (iluminacion, composicion, encuadre) mediante el trigger `moss_xvstyle` y una escala ajustable, util para ilustradores que quieren un estilo consistente sin reentrenar el modelo base.
- Prototipado con cuantizacion Q4_K_S en equipos con VRAM limitada: al ser un adaptador de 70,9 MiB aplicable en tiempo de ejecucion, permite experimentar con distintas cuantizaciones del modelo base sin duplicar ficheros.
- Produccion por lotes con semillas fijas: la validacion con semilla 42, CFG 3, 30 pasos y Euler/discrete muestra un flujo reproducible que se puede automatizar con los wrappers PowerShell y Bash incluidos en `examples/`.
- Pipelines con stable-diffusion.cpp: el formato GGUF y la etiqueta `lora:` se integran directamente en `sd-cli` y en builds con soporte MOSS, lo que facilita scripts de generacion desde linea de comandos.
- Comparacion de checkpoints de estilo: el repositorio permite alternar entre el checkpoint de 2000 pasos (archivado) y el Alternative de 1750 pasos con los selectores `primary` y `alternative`, para evaluar cual encaja mejor en un proyecto.
- Generacion artistica para adultos con control de dosis del estilo: escalas de 0,7 a 0,9 permiten mezclar el estilo del adaptador con el comportamiento del modelo base, util para evitar sobreestilizacion en prompts largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una validacion cualitativa (comparacion de imagenes stock frente a LoRA primary y Alternative con siete prompts, mismas condiciones: 1024x1024, 30 pasos, CFG 3, Euler/discrete, flow shift 5, semilla 42), pero sin metricas numericas. Se indica que 504/504 tensores LoRA se aplicaron en todas las ejecuciones del adaptador y que no se probaron ajustes de guia distintos de CFG 3 para esta conversion GGUF.

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo base en la informacion proporcionada. El adaptador anade una carga minima (70,9 MiB por fichero en F16 por encima del modelo base).
- Componentes obligatorios: transformer de difusion MOSS-Image-SFT-Q8_0.gguf (o Q4_K_S), codificador de texto Qwen3.5-9B, tokenizador oficial de MOSS y VAE oficial MOSS / FLUX.2. El coste dominante es el codificador de texto de 9B y el transformer de difusion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del modelo base y del codificador Qwen3.5-9B, no detallados en el repositorio.
- Despliegue: stable-diffusion.cpp con soporte MOSS (validado), aplicacion LoRA en tiempo de ejecucion; ejemplo con `sd-cli.exe` y wrappers PowerShell/Bash en `examples/`.
- Latencia y throughput: no disponibles; la configuracion validada es de 30 pasos con Euler/discrete y flow shift 5 a 1024x1024, con RNG de sampler en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Formato / compuerta | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gratenight/Moss-image-nsfw-uncensored-lora-GGUF | LoRA GGUF sobre Moss-Image | GGUF + stable-diffusion.cpp | 1024x1024 validado | Apache 2.0 | Hugging Face; repo 0,2 GB; 0 descargas, 0 likes en la informacion disponible |
| axiomofmind/Moss-image-nsfw-uncensored-lora | LoRA fuente (checkpoints originales) | Adaptadores para el modelo original | No aplica al adaptador | No disponible en la informacion proporcionada | Hugging Face (repositorio de origen) |
| axiomofmind/Moss-Image-SFT-GGUF | Modelo base de difusion | GGUF (Q8_0 validado, Q4_K_S) | 1024x1024 validado | No disponible en la informacion proporcionada | Hugging Face; requiere codificador Qwen3.5-9B y VAE |

No se dispone de datos de benchmarks ni de modelos competitivos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el adaptador genera imagenes sexualmente explicitas. Solo debe usarse con sujetos adultos ficticios y en jurisdicciones donde ese contenido sea legal; no se debe emplear con menores ni sujetos de edad ambigua, abuso, explotacion, coercion, imagenes no consentidas ni personas reales identificables sin consentimiento explicito.
- Etiquetado del repositorio: not-for-all-audiences; no adecuado para entornos generales ni para usuarios no verificados.
- No es un modelo autonomo: sin el transformer base, el codificador Qwen3.5-9B, el tokenizador y el VAE oficiales no puede generar imagenes.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero el autor no evalua la legalidad del uso en cada jurisdiccion; la responsabilidad del contenido recae en el usuario.
- Guia de parametros limitada: solo se valido CFG 3; no se probaron otros valores de CFG para esta conversion GGUF. Las escalas recomendadas son 0,7 para el checkpoint original y 0,7-0,9 (por defecto 0,8) para el Alternative.
- Riesgo de sobreestilizacion o artefactos con escalas altas, y reproducibilidad ligada a la configuracion exacta (semilla, sampler, scheduler, flow shift, RNG de CPU).
- Idiomas: no declarados; la model card solo documenta prompts de ejemplo en ingles.
- Sin garantias de rendimiento: el repositorio no publica benchmarks cuantitativos ni latencias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gratenight/Moss-image-nsfw-uncensored-lora-GGUF
- Modelo base: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- Repositorio de adaptadores de origen: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- Herramienta de inferencia: https://github.com/leejet/stable-diffusion.cpp
