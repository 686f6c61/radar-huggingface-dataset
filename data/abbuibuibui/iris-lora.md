# abbuibuibui/Iris-Lora

## Resumen

Iris-Lora es un adaptador LoRA de personaje para modelos de difusion SDXL, desarrollado por el usuario abbuibuibui, que reproduce el personaje Iris de la serie KonoSuba. El repositorio no contiene un modelo base, sino pesos LoRA que se aplican sobre waiIllustriousSDXL-v17 (linea principal), AutismMix Pony (subcarpeta `autism_pony/`) y MOSS-Image (subcarpeta `moss/`), tres familias de modelos base distintas que no deben mezclarse.

El modelo resuelve un caso muy concreto: generar imagenes consistentes de un personaje de anime con identidad visual estable (pelo rubio, ojos azules, coletas y ornamento de uvas) mediante tokens de activacion como `iris_konosuba` y `iris_konosuba_royal_dress`. Se entreno sobre un dataset de 40 imagenes fijas con captions estructurados, y el autor recomienda el checkpoint E6 a fuerza 0.8 en la linea WAI/Illustrious.

Su relevancia es de nicho: interesara a quienes generan fan art de personajes de anime con SDXL y quieren un LoRA ligero y documentado con evaluacion comparativa publicada de sus epochs. El repositorio ocupa 6.3 GB e incluye tres linajes de pesos, imagenes de muestra y registros de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (UNet + text encoders), libreria diffusers |
| Parametros totales | no disponible (LoRA de rango 32 en la linea WAI; rango 64 en la linea Pony) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos safetensors; el archivo E6 de Pony ocupa 456.544.324 bytes) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA de personaje, no de un modelo completo. En la linea principal (WAI/Illustrious) el adaptador se entrena con dimension 32 y alpha 16, aplicado a UNet y text encoders, con AdamW8bit, learning rate de 1e-4 para UNet y 5e-5 para text encoders, precision bf16 y buckets de 1024. El dataset consta de 40 imagenes fijas con captions del tipo `iris_konosuba, iris_konosuba_royal_dress, ...`, `keep_tokens=2` y repeticiones 4, durante 7 epochs planificados. Un resume produjo los checkpoints formales E5-E7 bajo el prefijo `iris_rE5S745*`.

La segunda linea (AutismMix Pony) se entreno con 40 imagenes, repeticiones 3, 7 epochs, rango 64 y alpha 32, aproximadamente 266 pasos de optimizador, con captions en prosa natural y sin tokens de vestuario separados. La tercera linea (MOSS-Image) se menciona en la model card, pero el texto disponible se corta antes de detallar su entrenamiento. No hay innovaciones tecnicas como decodificacion especulativa o atencion lineal: es un LoRA convencional de difusion.

## Capacidades

- Generacion de imagenes de anime del personaje Iris (KonoSuba) con identidad consistente mediante el token `iris_konosuba`.
- Control de vestuario mediante el token `iris_konosuba_royal_dress` en la linea WAI/Illustrious (unico outfit del dataset, 40/40 imagenes).
- Compatibilidad con prompts en ingles y documentacion en chino; los prompts de ejemplo son en ingles.
- Funciona como adaptador sobre tres bases distintas: waiIllustriousSDXL-v17 (raiz), AutismMix Pony (`autism_pony/`) y MOSS-Image (`moss/`), cada una con sus propios prompts y negativos.
- En la linea Pony, los captions en prosa permiten describir vestuario libremente en el prompt, sin token de outfit dedicado.
- No dispone de tool calling, razonamiento multi-paso, agentes, vision ni audio: es un generador de imagenes.

## Casos de uso

- Generacion de fan art de personaje: usar el LoRA E6 a fuerza 0.8 sobre waiIllustriousSDXL-v17 con el prompt de ejemplo (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216) para obtener retratos y cuerpos completos consistentes de Iris.
- Ilustracion de escenas con vestuario fijo: el token `iris_konosuba_royal_dress` mantiene el vestido real en toda la serie de imagenes, adecuado para proyectos que requieran coherencia visual de un mismo personaje.
- Prototipado de personajes para proyectos de anime o videojuego indie: el LoRA permite iterar sobre poses y expresiones (el autor publica evaluacion de retrato, tres cuartos, perfil, sentada y fondo complejo) antes de invertir en un modelo propio.
- Linea Pony para estilos mas estilizados: aplicar los pesos de `autism_pony/` sobre AutismMix Pony con los tags `score_9, score_8_up, ...` y negativos `source_pony, source_furry` para un look distinto verificado (rubio palido, ojos azules).
- Comparacion de checkpoints y fuerzas: el repositorio incluye una matriz de evaluacion (10 escenas x pesos 0.4/0.6/0.8/1.0) que sirve como referencia para elegir el checkpoint y la fuerza adecuados en un flujo de trabajo.
- Integracion en pipelines de generacion por lotes con diffusers: al ser pesos safetensors compatibles con diffusers, se pueden cargar como LoRA en scripts de inferencia para producir variaciones de un personaje a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. El autor publica una evaluacion cualitativa horizontal (rondas de imagenes comparando E5, E6 y E7 a distintas fuerzas, con 10 escenas), que concluye que E6 a 0.8 es la mejor opcion global en la linea WAI/Illustrious. No hay metricas cuantitativas como FID, CLIP score ni comparaciones numericas con otros LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base SDXL sobre el que se aplique el LoRA, no del adaptador en si.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al ser SDXL, el requisito lo marca la base, no el LoRA.
- Cabe en GPU de consumo: no disponible como dato del repositorio; el LoRA en si es ligero (el archivo E6 de la linea Pony ocupa unos 456 MB), pero la inferencia depende de la base SDXL.
- Opciones de despliegue: libreria diffusers (indicada en la model card) y, por el formato safetensors, cualquier runtime compatible con LoRA SDXL; no se detallan otras opciones como ComfyUI o Automatic1111 en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Se puede senalar que el propio repositorio contiene tres linajes de LoRA del mismo personaje (WAI/Illustrious, AutismMix Pony y MOSS-Image), que funcionan como alternativas entre si pero sobre bases distintas y no son intercambiables. No hay comparacion con LoRA de otros autores ni con modelos de personaje de terceros.

## Limitaciones y advertencias

- Solo hay un token de vestuario (`iris_konosuba_royal_dress`) en la linea WAI/Illustrious; otras ropas requieren prompts explicitos y, sin el token de outfit, el vestido real tiende a filtrarse en la generacion.
- Los tres linajes (WAI/Illustrious en la raiz, `autism_pony/` y `moss/`) no deben mezclarse: cada uno requiere su modelo base, prompts y negativos propios.
- La licencia CreativeML OpenRAIL-M cubre los pesos, pero el personaje pertenece a sus titulares de derechos; el autor indica uso fan no comercial.
- Es un derivado no oficial; no hay respaldo del titular de la franquicia.
- La evaluacion es cualitativa y limitada (10 escenas, sin metrica cuantitativa); el checkpoint recomendado E6 es una eleccion del autor, no un resultado medido con benchmarks.
- La linea MOSS-Image aparece mencionada pero el texto disponible se corta antes de detallar su entrenamiento, por lo que su comportamiento y requisitos no estan documentados aqui.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de modelos de lenguaje; en generacion de imagenes el riesgo es de deriva de estilo o de identidad fuera de la distribucion del dataset de 40 imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Iris-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/Iris-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/Iris-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/Iris-Dataset
- Notas de evaluacion (ruta en el repo): `evaluation/横向测评记录.md`
- README en chino (ruta en el repo): `README_zh.md`
