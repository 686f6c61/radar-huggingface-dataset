# abbuibuibui/Yue-Lora

## Resumen

Yue-Lora es un LoRA de personaje no oficial para el modelo Yue de la serie *Arifureta: From Commonplace to World's Strongest*, entrenado sobre la base AutismMix Pony (una variante de SDXL orientada a estética Pony). Lo publica el usuario abbuibuibui en Hugging Face bajo la librería diffusers, con un repositorio de 3,2 GB que contiene los pesos de la rama AutismMix Pony en la carpeta `autism_pony/`.

El modelo resuelve la generación consistente de un personaje concreto (pelo rubio largo, ojos rojos y lazo negro) mediante un trigger token `yue` y descripciones en lenguaje natural de la ropa y la pose. Es relevante para creadores que trabajan con pipelines de Stable Diffusion XL y quieren un LoRA de personaje listo para usar, aunque su alcance es muy acotado: solo la rama AutismMix Pony está publicada y el autor advierte explícitamente de que no debe cargarse sobre Illustrious ni MOSS.

Los pesos se entrenaron con 63 imágenes fijas, 2 repeticiones, 7 épocas, rango 64 y alpha 32, unos 221 pasos de optimizador. El archivo recomendado es `autism_pony/yue-000006.safetensors` (época E6) a peso 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SDXL (base AutismMix Pony) |
| Parametros totales | no disponible (pesos LoRA; rango 64, alpha 32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (prompts y documentacion) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (carpeta `autism_pony/`) |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) de rango 64 y alpha 32 aplicado sobre un modelo de difusion SDXL, en concreto la variante AutismMix Pony. El entrenamiento empleo 63 imágenes fijas con 2 repeticiones durante 7 épocas, lo que supone aproximadamente 221 pasos de optimizador. Las captions son prosa en lenguaje natural; no existe un token separado para describir la ropa, por lo que la indumentaria debe indicarse en el prompt.

El repositorio expone varias épocas: `yue-000001` a `yue-000006` corresponden a E1–E6, y el archivo sin numerar `autism_pony/yue.safetensors` corresponde a E7 (no recomendado). La versión recomendada es E6 a peso 1.0, con SHA-256 `be67f722491b6a20e682cfaea1a40cec7daae305e80a05a1fc876c27065e2c09` y un tamano de 456.507.172 bytes. Las imágenes de muestra se generaron en AutismMix Confetti con 832×1216, Euler a, 24 pasos, CFG 6 y CLIP skip 2.

## Capacidades

- Generación de imágenes de un personaje concreto (Yue) con apariencia consistente: pelo rubio largo, ojos rojos y lazo negro.
- Control de indumentaria y pose mediante prompts en lenguaje natural (abrigo blanco, armadura oscura, vehículo, etc.).
- Trigger token `yue` para activar el personaje.
- Prompts de calidad propios de la estética Pony (`score_9, score_8_up, score_7_up, source_anime`).
- Soporte de prompts negativos específicos para evitar rasgos de otros personajes.
- Compatible con la librería diffusers y con el ecosistema SDXL.
- No dispone de tool calling, razonamiento multi-paso, visión, audio ni modo thinking; es un modelo exclusivamente de generación de imagen.

## Casos de uso

- **Ilustración de fan art con personaje consistente**: usar el trigger `yue` junto con la receta recomendada para generar retratos y escenas del personaje con apariencia estable entre generaciones.
- **Creación de hojas de personaje para proyectos narrativos**: generar variantes de indumentaria (abrigo blanco, armadura oscura) manteniendo los rasgos faciales y el color de pelo mediante prompts descriptivos.
- **Prototipado rápido de escenas para cómic o novela ligera**: combinar el LoRA con prompts de plano medio y fondo interior para obtener bocetos de escena en 832×1216 con 24 pasos.
- **Generación de material promocional de fan project**: producir imágenes de portada o banners usando AutismMix Confetti como base, tal y como el autor verificó en las muestras.
- **Integración en pipelines de diffusers**: cargar el LoRA con la API de diffusers en scripts de generación por lotes para producir conjuntos de imágenes de un mismo personaje.
- **Experimentación con pesos de LoRA**: comparar las épocas E1–E7 para estudiar el efecto del sobreentrenamiento en un LoRA de personaje con un dataset pequeño (63 imágenes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un LoRA sobre SDXL, los requisitos son los del modelo base SDXL (habitualmente 8–12 GB en FP16 para inferencia, según resolución y optimizaciones).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información; depende del modelo base AutismMix Pony/SDXL.
- Opciones de despliegue: librería diffusers (indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles; la model card solo indica 24 pasos, CFG 6 y resolución 832×1216 para las muestras.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Se puede señalar que existen otros LoRA de personaje para SDXL y para la familia Pony, pero no se dispone de cifras verificables para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Solo está publicada la rama AutismMix Pony; el autor advierte de que no debe cargarse sobre Illustrious ni MOSS.
- El archivo `autism_pony/yue.safetensors` (E7) no es el recomendado; debe usarse E6 a peso 1.0.
- Dataset muy pequeño (63 imágenes), lo que puede limitar la generalización a poses, ángulos e indumentarias no vistas.
- No hay token separado para la ropa: la indumentaria debe describirse en el prompt, lo que puede provocar inconsistencias si no se detalla.
- Riesgo de fuga de rasgos de otros personajes si no se emplea el prompt negativo recomendado.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable; es necesario revisar sus cláusulas antes de producción.
- Es un derivado hecho por fans, no un producto oficial; los derechos del personaje y de la obra original pertenecen a sus titulares.
- No se han publicado evaluaciones exhaustivas: las tres imágenes de muestra son una selección, no una matriz de evaluación completa.
- No hay datos de benchmarks ni de rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abbuibuibui/Yue-Lora
- README en chino: ./README_zh.md (referenciado en la model card)
- Carpeta de pesos: `autism_pony/` dentro del repositorio
- Carpeta de muestras: `showcase_autism_pony/` dentro del repositorio
