# Kevin2927/Moss-image-nsfw-uncensored-lora-GGUF

## Resumen

MOSS-image-nsfw-uncensored-lora-GGUF es un repositorio de adaptadores LoRA en formato GGUF (F16) para el modelo de difusion MOSS-Image, alojado por el usuario Kevin2927. No es un modelo completo: contiene unicamente los pesos LoRA que se aplican en tiempo de inferencia sobre el transformer de difusion base `axiomofmind/Moss-Image-SFT-GGUF` para dotarlo de estilos fotograficos de contenido adulto. El repositorio deriva de los LoRA originales de `axiomofmind/Moss-image-nsfw-uncensored-lora`, de los que ofrece conversiones GGUF separadas.

El paquete incluye dos adaptadores de rango 16 y alpha 16, cada uno de 70,9 MiB con 504 tensores LoRA en F16, que se activan mediante la frase disparadora `moss_xvstyle` al inicio del prompt. El adaptador `Alternative-1750` corresponde al checkpoint por defecto del repositorio fuente (1.750 pasos, 130 imagenes) y `MOSS-Image-NSFW-Uncensored-LoRA-F16` preserva el checkpoint original de 2.000 pasos sobre 221 imagenes. La relevancia es acotada: sirve exclusivamente para pipelines de generacion de imagen con stable-diffusion.cpp que requieran este estilo concreto y acepten contenido para adultos.

La licencia declarada es Apache 2.0, pero el contenido es NSFW y el acceso esta marcado como not-for-all-audiences.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, alpha 16) sobre transformer de difusion MOSS-Image |
| Parametros totales | No disponible (adaptador: 504 tensores LoRA F16, 70,9 MiB por fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | F16 exclusivamente para el adaptador; el base admite Q8_0 (validado) y Q4_K_S |
| Idiomas soportados | No disponible (los prompts dependen del codificador de texto Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (504 tensores F16 por adaptador) |

Componentes externos requeridos (no incluidos en el repositorio): transformer base MOSS-Image en GGUF, codificador de texto Qwen3.5-9B, `tokenizer.json` oficial de MOSS y VAE oficial MOSS / FLUX.2. Version de stable-diffusion.cpp con soporte MOSS.

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo completo, sino adaptadores LoRA pensados para inyeccion en tiempo de ejecucion en el transformer de difusion MOSS-Image. Cada adaptador tiene rango 16 y alpha 16 y se exporta como ficheros GGUF F16 con 504 tensores. El codificador de texto de la tuberia es Qwen3.5-9B y el VAE es el de MOSS / FLUX.2.

Los datos de entrenamiento de los adaptadores originales no se detallan en la informacion disponible. La model card indica dos checkpoints: uno de 2.000 pasos entrenado sobre 221 imagenes (archivado como `original-checkpoint-2000/` en el repositorio fuente) y otro de 1.750 pasos entrenado sobre 130 imagenes enfocadas, que es el actual por defecto. No se especifica tecnica de ajuste, hiperparametros completos ni composicion del dataset mas alla del numero de imagenes y pasos.

## Capacidades

- Generacion de imagenes fotorrealistas de contenido adulto explicito en combinacion con el base MOSS-Image-SFT-GGUF.
- Control de intensidad del estilo mediante la escala LoRA (valores recomendados: 0,7 para el checkpoint original; 0,7-0,9, con 0,8 como punto de partida, para el checkpoint alternativo de 1.750 pasos).
- Activacion del estilo mediante la frase disparadora textual `moss_xvstyle`, colocada al inicio del prompt.
- Aplicacion en tiempo de ejecucion con seleccion de fichero y escala mediante la etiqueta `<lora:...>`.
- Soporte de resolucion de 1024x1024 en la configuracion validada (CFG 3, 30 pasos, Euler/discrete, flow shift 5).
- Sondeo deterministico mediante fijacion de semilla y RNG en CPU (semilla 42 en las pruebas).
- No soporta tool calling, razonamiento multietapa, capacidades multimodales de entrada ni audio; es un adaptador de text-to-image.

## Casos de uso

- Generacion editorial para adultos en pipelines locales: el adaptador se aplica sobre MOSS-Image-SFT-GGUF en stable-diffusion.cpp con la etiqueta `<lora:...>` y permite generar composiciones de estudio o "boudoir" con control de escala, sin crear un modelo fusionado por cada cuantizacion.
- Iteracion rapida de prompts con un unico base GGUF: al no requerir fusión previa, se puede comparar en la misma sesion el base stock frente al adaptador con escala 0,7 y 0,8 usando la misma semilla.
- Validacion comparativa de checkpoints: el repositorio expone dos adaptadores (original de 2.000 pasos y alternativo de 1.750 pasos) para evaluar diferencias estilisticas sobre los mismos prompts y semilla.
- Prototipado en trabajo con cuantizaciones Q4_K_S y Q8_0: al compartir arquitectura y objetivos LoRA, el adaptador es aplicable al base Q4_K_S y validado en Q8_0, útil para equipos con VRAM limitada.
- Automatizacion en lote con scripts PowerShell/Bash: los wrappers de `examples/` permiten lanzar generaciones por lotes de prompts con el trigger y la escala fijados.
- Investigacion sobre adaptadores LoRA en formato GGUF: el repositorio sirve como ejemplo reproducible de conversion F16 de tensores LoRA y verificacion SHA-256 por fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una validacion cualitativa con siete prompts para adultos sobre MOSS-Image-SFT-Q8_0, mostrando imagenes comparativas entre el base stock, el adaptador original a escala 0,7 y el checkpoint alternativo a escala 0,8, con 504/504 tensores LoRA aplicados en cada ejecucion. No hay metricas numericas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM del adaptador: minima; cada fichero GGUF ocupa 70,9 MiB.
- VRAM total: determinada por el transformer base MOSS-Image cuantizado, el codificador Qwen3.5-9B y el VAE; la informacion disponible no proporciona cifras.
- Configuracion validada: transformer Q8_0, resolucion 1024x1024, 30 pasos, CFG 3, Euler/discrete, flow shift 5. Comprobar con Q4_K_S reduce el consumo del transformer.
- GPU recomendadas: no disponibles en la informacion del repositorio. Dado el codificador de texto de 9B y la resolucion 1024x1024, se anticipa necesidad de GPU con VRAM sustancial, pero sin dato confirmado.
- Despliegue: stable-diffusion.cpp compilado con soporte MOSS (`sd-cli`), con `--lora-model-dir`, `--lora-apply-mode at_runtime`, `--cfg-scale 3`, `--steps 30`, `--sampling-method euler`, `--scheduler discrete`, `--flow-shift 5`, `-W 1024 -H 1024`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este adaptador (LoRA GGUF F16) | LoRA fuente en formato original (`axiomofmind/Moss-image-nsfw-uncensored-lora`) | Base Studio (`axiomofmind/Moss-Image-SFT-GGUF`) |
|---|---|---|---|
| Tipo | Adaptador LoRA GGUF | Adaptador LoRA | Modelo base completo cuantizado |
| Tamano | 70,9 MiB por fichero | No disponible | No disponible |
| Contexto / resolucion | 1024x1024 validada | No disponible | Misma arquitectura MOSS |
| Licencia | Apache 2.0 | No disponible | No disponible |
| Uso previsto | Inferencia en stable-diffusion.cpp | Fusión o inferencia en el stack soportado por el autor | Generacion base sin estilo adulto |

No hay otros adaptadores LoRA GGUF comparables en la informacion disponible.

## Limitaciones y advertencias

- Contenido NSFW: el modelo genera imagenes sexualmente explicitas. Uso restringido a adultos y a jurisdicciones donde ese contenido sea legal.
- Prohibido su uso con personas menores o de edad ambigua, abuso, explotacion, coaccion, imagenes no consentidas o representaciones sexualizadas de personas reales identificables sin consentimiento explicito.
- Licencia Apache 2.0 en el repositorio, pero la responsabilidad legal sobre el contenido generado recae en el usuario.
- Repositorio sin descargas ni "likes" en el momento del registro; no hay evidencia comunitaria de estabilidad en versiones distintas de stable-diffusion.cpp.
- CFG distinto de 3 no fue probado para la conversion GGUF; la escala LoRA recomendada depende del checkpoint (0,7 para el original; 0,7-0,9 para el alternativo).
- La etiqueta `<lora:...>` y la frase `moss_xvstyle` son obligatorias para activar el estilo; sin ellas el resultado equivale al base stock.
- El adaptador no contiene el transformer, codificador de texto, tokenizer ni VAE; una mala configuracion de esos componentes impide la ejecucion.
- No aplica a vLLM, llama.cpp, Ollama ni TGI: es un adaptador de difusion para stable-diffusion.cpp.
- Sesgos conocidos: no disponibles. Riesgo de alucinacion en sentido visual: no cuantificado.
- No hay soporte multilingue documentado en el adaptador; los prompts dependen del codificador Qwen3.5-9B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kevin2927/Moss-image-nsfw-uncensored-lora-GGUF
- Modelo base: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- LoRA fuente: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- Motor de inferencia: https://github.com/leejet/stable-diffusion.cpp
