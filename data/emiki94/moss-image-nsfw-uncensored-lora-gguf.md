# Emiki94/Moss-image-nsfw-uncensored-lora-GGUF

## Resumen

MOSS-Image NSFW Uncensored LoRA GGUF es un adaptador LoRA de rango 16 convertido a formato GGUF F16, diseñado para aplicarse en tiempo de inferencia sobre el modelo base axiomofmind/Moss-Image-SFT-GGUF, un transformer de difusión para generación de imágenes texto-a-imagen. Lo publica el usuario Emiki94 como conversión independiente de los adaptadores originales de axiomofmind, y su función es añadir un estilo de fotografía adulta explícita al modelo base sin necesidad de fusionar los pesos ni de generar un modelo combinado por cada cuantización o escala.

El adaptador no contiene el transformer de difusión, el codificador de texto Qwen3.5-9B, el tokenizer ni el VAE: solo incluye los 504 tensores LoRA en F16 (unos 70,9 MiB por fichero). Está pensado para el ecosistema stable-diffusion.cpp con soporte MOSS, y su relevancia es práctica: permite ajustar la intensidad del estilo en tiempo de ejecución (escalas 0,7-0,9) manteniendo el modelo base cuantizado (Q8_0 validado, Q4_K_S compatible por arquitectura).

La licencia declarada es Apache 2.0, pero el contenido es explícitamente para adultos y el repositorio está marcado como no apto para todas las audiencias. Se distribuyen dos checkpoints: uno de 2.000 pasos entrenado sobre 221 imágenes (archivado en el repo original) y otro de 1.750 pasos entrenado sobre 130 imágenes (el predeterminado actual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer de difusion MOSS |
| Parametros totales | 37.158.912 (tensores del adaptador; el modelo base no esta incluido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen) |
| Tipos de cuantizacion | F16 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible (el prompt se procesa via codificador de texto Qwen3.5-9B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (504 tensores LoRA F16, rango 16, alpha 16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre las capas objetivo del transformer de difusion MOSS. Se publica como dos ficheros GGUF F16 de 70,9 MiB cada uno, con 504 tensores LoRA cada uno, verificables por SHA-256. La aplicación se realiza en tiempo de ejecución (`--lora-apply-mode at_runtime`) sobre el modelo base cuantizado, de modo que la fuerza del adaptador es un parámetro ajustable en la invocación (`<lora:fichero:escala>`).

El entrenamiento se realizó sobre conjuntos de imágenes de fotografía adulta: el checkpoint original de 2.000 pasos usó 221 imágenes y el checkpoint alternativo de 1.750 pasos usó 130 imágenes en un run más focalizado. La frase de activación aprendida es `moss_xvstyle`, que debe colocarse al inicio del prompt. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificación; el adaptador hereda la arquitectura del modelo base MOSS (transformer de difusión con flow matching, sampler Euler/discrete, flow shift 5).

## Capacidades

- Generación de imágenes texto-a-imagen con estilo de fotografía adulta explícita, condicionada por la frase de activación `moss_xvstyle`.
- Aplicación en tiempo de ejecución sobre el modelo base MOSS cuantizado, con escala de LoRA ajustable (0,7-0,9 recomendado).
- Compatibilidad con stable-diffusion.cpp con soporte MOSS (build específico).
- Funcionamiento con el codificador de texto Qwen3.5-9B, el tokenizer oficial MOSS y el VAE oficial MOSS/FLUX.2.
- Validación con resolución 1024×1024, 30 pasos, CFG 3, sampler Euler/discrete, flow shift 5 y semilla fija.
- No incluye capacidades de texto, razonamiento, código, tool calling, agentes ni visión: es exclusivamente un adaptador de imagen.
- No se documentan capacidades multilingües propias; dependen del codificador de texto del modelo base.

## Casos de uso

- Creación de fotografía adulta ficticia para ilustración editorial: el adaptador añade un estilo fotográfico consistente (composición boudoir, luz lateral suave) sobre el modelo base, con la escala ajustable para controlar la intensidad del estilo.
- Producción de contenido para plataformas de adultos con sujetos ficticios claramente adultos: el flujo con stable-diffusion.cpp y semilla fija permite reproducir resultados y mantener coherencia entre lotes.
- Experimentación artística con estilos fotográficos: al ser un LoRA de rango 16 aplicado en runtime, se puede combinar con distintas cuantizaciones del modelo base (Q8_0, Q4_K_S) sin reentrenar ni fusionar pesos.
- Evaluación comparativa de checkpoints: los dos ficheros publicados (2.000 pasos/221 imágenes y 1.750 pasos/130 imágenes) permiten comparar el efecto de distintos regímenes de entrenamiento sobre el mismo prompt y semilla.
- Integración en pipelines locales de generación de imagen: el formato GGUF y stable-diffusion.cpp permiten ejecución en entornos sin GPU de datacenter, con control explícito de parámetros de muestreo.
- Investigación sobre adaptadores de bajo rango en difusión: el repositorio documenta la validación de los 504 tensores aplicados y las escalas recomendadas, útil para estudiar el efecto de la escala LoRA en la fidelidad al prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, CLIP score, etc.) en la información disponible. La model card incluye una validación cualitativa con siete prompts explícitos para adultos, comparando el modelo base sin adaptador frente a los dos checkpoints del LoRA con los mismos parámetros (1024×1024, 30 pasos, CFG 3, Euler/discrete, flow shift 5, semilla 42). En todas las ejecuciones con adaptador, stable-diffusion.cpp reportó 504/504 tensores LoRA aplicados. No se proporcionan métricas numéricas de calidad.

## Requisitos de hardware

- El adaptador en sí ocupa 70,9 MiB por fichero; el requisito real lo marca el modelo base MOSS cuantizado y el codificador de texto Qwen3.5-9B.
- El codificador de texto Qwen3.5-9B es el componente más pesado en memoria; se recomienda GPU con al menos 16-24 GB de VRAM para el conjunto base + encoder + VAE en Q8_0 a 1024×1024, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible de forma oficial; por el tamaño del encoder, se esperan A100/H100 para producción y RTX 4090 o superiores para uso local.
- Compatibilidad con GPU de consumo: probable en modelos con 24 GB o más si se cuantiza el encoder; no confirmado en la información disponible.
- Despliegue: stable-diffusion.cpp con soporte MOSS (validado), mediante `sd-cli.exe` con `--diffusion-model`, `--llm`, `--vae`, `--tokenizer` y `--lora-model-dir`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image NSFW Uncensored LoRA GGUF (este) | LoRA GGUF F16 sobre MOSS | 37,2 M (adaptador) | no aplica | Apache 2.0 | Hugging Face (0 descargas) |
| axiomofmind/Moss-image-nsfw-uncensored-lora | LoRA original (formato fuente) | no disponible | no aplica | no disponible | Hugging Face |
| axiomofmind/Moss-Image-SFT-GGUF | Modelo base MOSS en GGUF | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Contenido exclusivamente para adultos: el adaptador genera imagenes sexuales explícitas y solo debe usarse en jurisdicciones donde sea legal, con sujetos ficticios claramente adultos.
- Prohibido su uso con menores o sujetos de edad ambigua, abuso, explotación, coerción, imágenes no consentidas o representaciones sexualizadas de personas reales identificables sin consentimiento explícito.
- No contiene el modelo base, el codificador de texto, el tokenizer ni el VAE: sin esos componentes no es funcional.
- Requiere una build de stable-diffusion.cpp con soporte MOSS; otras herramientas (ComfyUI, A1111) no están validadas en la información disponible.
- Solo se validó con el modelo base Q8_0 y CFG 3; otros ajustes de CFG no se probaron para esta conversión GGUF.
- La escala recomendada difiere entre checkpoints (0,7 para el original de 2.000 pasos; 0,7-0,9, con 0,8 como punto de partida, para el alternativo de 1.750 pasos).
- Riesgo de sesgos y de alucinación visual inherente a los modelos de difusión; no se documentan evaluaciones de sesgo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: no hay evidencia de uso comunitario ni de mantenimiento.
- La licencia Apache 2.0 se declara en el repositorio, pero el contenido explícito puede estar sujeto a restricciones adicionales según la plataforma o la jurisdicción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Emiki94/Moss-image-nsfw-uncensored-lora-GGUF
- LoRA original: https://huggingface.co/axiomofmind/Moss-image-nsfw-uncensored-lora
- Modelo base GGUF: https://huggingface.co/axiomofmind/Moss-Image-SFT-GGUF
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
