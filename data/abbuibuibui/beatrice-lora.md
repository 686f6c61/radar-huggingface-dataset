# abbuibuibui/Beatrice-Lora

## Resumen

Beatrice-Lora es un conjunto de adaptadores LoRA de personaje para modelos de difusion SDXL, centrado en el personaje Beatrice de la serie *Re:Zero − Starting Life in Another World*. Lo publica el usuario abbuibuibui en Hugging Face y no es un modelo de lenguaje, sino un conjunto de pesos LoRA que se aplican sobre modelos base de generacion de imagenes de la familia SDXL/Illustrious. El repositorio agrupa tres linajes distintos: los pesos originales para waiIllustriousSDXL v17 en la raiz, una variante para AutismMix Pony en `autism_pony/` y otra para MOSS-Image en `moss/`.

El adaptador principal se entreno sobre waiIllustriousSDXL v17 con un dataset de 70 imagenes fijas de un unico atuendo, con dimension LoRA de 32 y alpha de 16. Se publican siete epocas formales (E1-E7), con E6 (`beatrice_rE1S77-000006.safetensors`) como opcion recomendada a fuerza 0.8. El repositorio ocupa 6.3 GB y acumula 552 descargas.

Su relevancia es acotada: interesa a quienes generan imagenes anime con SDXL y necesitan consistencia de personaje para un personaje concreto. No es un modelo de proposito general ni compite con LLM; su evaluacion debe hacerse en terminos de fidelidad al personaje, estabilidad a distintas fuerzas y compatibilidad con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (UNet + text encoder), no disponible el detalle exacto de capas |
| Parametros totales | no disponible (adaptador LoRA; el fichero E6 de AutismMix Pony ocupa 456.596.308 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes) |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16 durante entrenamiento) |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo aplicado sobre un modelo de difusion SDXL. La model card indica dimension LoRA 32 y alpha 16, optimizador AdamW8bit, learning rate de 1e-4 para la UNet y 5e-5 para el text encoder, precision bf16 y buckets de 1024. Se entrenaron 7 epocas sobre 70 imagenes fijas de un unico atuendo, con captions que comienzan por `beatrice_rezero, beatrice_red_dress, ...`, `keep_tokens=2` y repeats=2. La epoca E7 se genero a partir de un resume (`beatrice_rE7S868`).

El repositorio contiene tres linajes que no deben mezclarse: los pesos raiz para waiIllustriousSDXL v17, los de `autism_pony/` para AutismMix Pony (con E1-E6 numerados y `beatrice.safetensors` como E7) y los de `moss/` para MOSS-Image. La model card advierte explicitamente de no mezclar modelos base, prompts ni negativos entre linajes. Para el linaje AutismMix Pony, los captions son prosa en lenguaje natural y no hay tokens de atuendo separados; la apariencia verificada es pelo rubio crema largo en taladros, ojos azules con pupilas rosas en forma de mariposa.

## Capacidades

- Generacion de imagenes anime de un personaje concreto (Beatrice de Re:Zero) mediante LoRA sobre SDXL.
- Consistencia de identidad mediante el token `beatrice_rezero` (pelo rubio, taladros gemelos, ojos azules, lazo, cinta).
- Control de atuendo mediante el token `beatrice_red_dress` en el linaje WAI/Illustrious.
- Ajuste de fuerza del adaptador (valor recomendado 0.8 en el linaje principal; 1.0 en AutismMix Pony).
- Compatibilidad con prompts en ingles y documentacion en chino.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto: es un modelo de difusion.

## Casos de uso

- Ilustracion de fan art: aplicar el LoRA a fuerza 0.8 sobre waiIllustriousSDXL v17 con el prompt de ejemplo de la model card para obtener retratos y cuerpo entero consistentes del personaje.
- Generacion de fondos de pantalla y avatares: usar la configuracion recomendada (Euler a, 28 pasos, CFG 4.5, CLIP skip 2, 832x1216) para producir imagenes verticales de alta resolucion.
- Series de imagenes con consistencia de personaje: mantener el token `beatrice_rezero` y variar solo la escena (exterior, noche, fondo complejo) para construir un conjunto coherente.
- Prototipado de escenas para proyectos de fan fiction o comics amateur: combinar el LoRA con prompts de escena y atuendo para generar viñetas de referencia.
- Evaluacion comparativa de epocas: usar los ficheros E1-E7 publicados para comparar fidelidad y estabilidad a distintas fuerzas, segun la evaluacion horizontal incluida en el repositorio.
- Experimentacion con linajes alternativos: aplicar los pesos de `autism_pony/` sobre AutismMix Pony (E6 a 1.0) o los de `moss/` sobre MOSS-Image para comparar estilos entre familias de modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una evaluacion horizontal cualitativa (rondas 1 y 3, con imagenes de cara, tres cuartos, perfil, vestido rojo, sentada, fondo simple, fondo complejo, sin atuendo y sin trigger) y concluye que E6 ofrece el mejor equilibrio general a 0.8, con E7 cercano. No hay metricas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SDXL, la VRAM depende del modelo base y del pipeline de difusion, no del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base SDXL y de la configuracion de inferencia.
- Opciones de despliegue: libreria `diffusers` (indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de LoRA de personaje para SDXL ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero si hay riesgo de deriva de identidad o de atuendo a fuerzas bajas (la model card advierte que a fuerza baja puede perderse la pequena corona).
- Limitaciones de contexto o idioma: prompts y documentacion en ingles y chino; no se documenta soporte para otros idiomas.
- Restricciones de licencia: CreativeML OpenRAIL-M para los pesos; los derechos del personaje pertenecen a sus titulares originales y la model card indica uso fan no comercial.
- Caveats para produccion: no mezclar los tres linajes (WAI/Illustrious, AutismMix Pony, MOSS-Image) ni sus modelos base, prompts o negativos. El linaje principal esta pensado para waiIllustriousSDXL / familia Illustrious. Solo hay un token de atuendo en el linaje principal y no hay atuendo alternativo en este conjunto. El diseno es estilizado e infantil; la model card pide uso responsable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abbuibuibui/Beatrice-Lora
- Dataset en Hugging Face: https://huggingface.co/datasets/abbuibuibui/Beatrice-Dataset
- Modelo en ModelScope: https://www.modelscope.cn/models/abbuibuibui/Beatrice-Lora
- Dataset en ModelScope: https://www.modelscope.cn/datasets/abbuibuibui/Beatrice-Dataset
- README en chino: ./README_zh.md (relativo al repositorio)
- Notas de evaluacion: ./evaluation/横向测评记录.md (relativo al repositorio)
