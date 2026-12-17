# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 es un adaptador LoRA/LoKR de text-to-image publicado por el usuario ifmylove2011 sobre los modelos base krea/Krea-2-Raw y krea/Krea-2-Turbo. El repositorio agrupa una serie de adaptadores de identidad (personajes concretos, principalmente figuras femeninas) entrenados con la técnica LoKR de rango completo, pensados para generar retratos fotorrealistas de personas específicas a partir de prompts de texto. El autor lo describe explícitamente como un experimento personal de entrenamiento y estética, no como un producto listo para producción.

El paquete se distribuye en formato diffusers con un tamaño de repositorio de 7,2 GB, licencia Apache 2.0 y un pipeline text-to-image. La relevancia práctica está en que demuestra el flujo de trabajo actual de personalización de modelos de difusión de última generación (Krea 2 en variantes Raw y Turbo, con cuantización fp8 e int8) mediante LoKR, y en que documenta con detalle los parámetros de inferencia recomendados (8 pasos, sampler euler con beta/beta57, CFG 1, resolución 960x1280, peso LoRA 1.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/LoKR sobre modelo de difusion text-to-image (base: Krea-2-Raw / Krea-2-Turbo) |
| Parametros totales | No disponible (adaptador; el modelo base no declara cifra en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | El autor recomienda usar el base en fp8 (krea2 turbo fp8) o int8; el adaptador se distribuye en el repo diffusers |
| Idiomas soportados | No disponible como campo estructurado; el autor indica que los prompts en ingles funcionan mejor y que algunos conceptos propios del chino pueden requerir prompt en chino |
| Licencia | Apache 2.0 |
| Formato de pesos | Diffusers (repositorio de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango del tipo LoKR (variante de LoRA basada en factorización de Kronecker) entrenado sobre Krea-2-Raw y compatible, segun el autor, tanto con Krea-2-Raw como con Krea-2-Turbo. El autor indica que probo distintas configuraciones y se decanto por LoKR de rango completo porque equilibra mejor generalizacion, detalle y similitud facial, y porque funciona mejor cuando el material de entrenamiento tiene calidad limitada.

Cada adaptador de la serie se asocia a una identidad concreta mediante un token de activacion que es el nombre propio de la persona (normalmente en chino, y en algunos casos en ingles, indicado en la marca de agua de las imagenes de ejemplo con el formato "girlslikekrea2 for xxx"). El entrenamiento se realizo presumiblemente con imagenes de las personas objetivo, aunque el autor no publica el numero de imagenes, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset. No se documenta el uso de tecnicas de alineacion como RLHF o DPO, algo esperable en un modelo de difusion.

## Capacidades

- Generacion de imagenes fotorrealistas de identidades concretas (retratos de personas) condicionada por prompt de texto y token de activacion.
- Compatibilidad con dos variantes del modelo base: Krea-2-Raw (calidad maxima, mas pasos) y Krea-2-Turbo (pocos pasos, 8 en la configuracion recomendada).
- Control de intensidad del adaptador: el autor recomienda un rango de 0,8 a 1,5; por encima de 2,0 aparecen deformaciones faciales evidentes.
- Buen rendimiento en planos medios y cercanos; el rendimiento cae en planos lejanos y a resolucion de 1 MP, mejorando al aumentar la resolucion.
- Comprension de prompts en ingles (mejor seguimiento) y en chino para ciertos conceptos propios; el autor advierte de que la comprension del chino sigue siendo limitada y cita el caso de "peach" representado como manzana.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento, por tratarse de un modelo de difusion text-to-image.

## Casos de uso

- Exploracion artistica y estudios de personaje: generar variaciones consistentes de una identidad concreta con distintos encuadres, iluminacion y vestuario usando el token de activacion correspondiente y un peso LoRA entre 0,8 y 1,5.
- Prototipado de direccion de arte para proyectos creativos: producir referencias visuales rapidas en 8 pasos con Krea-2-Turbo fp8 a 960x1280, utiles para validar una idea antes de pasar a un pipeline de mayor calidad con Krea-2-Raw.
- Investigacion sobre personalizacion de modelos de difusion: el repositorio sirve como referencia reproducible de un esquema LoKR de rango completo sobre Krea 2, con hiperparametros de inferencia documentados (euler + beta/beta57, CFG 1).
- Evaluacion comparativa de metodos de adaptacion: util para comparar LoKR frente a LoRA clasico en terminos de similitud, generalizacion y robustez ante datasets de baja calidad.
- Generacion de imagenes para portfolios o galerias personales de prueba, siempre que se respete la prohibicion de uso para suplantacion o engano.
- Integracion en flujos de trabajo con diffusers: al estar empaquetado como repositorio diffusers, puede cargarse mediante la API de Python y combinarse con otros adaptadores (el autor indica que sus ejemplos se generaron sin otros LoRA).
- Experimentacion con prompts bilingues: comparar el seguimiento de prompts en ingles frente a chino para conceptos culturalmente especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas cuantitativas como FID, CLIP score o similitud facial medida; solo aporta valoraciones cualitativas sobre similitud en planos medios y cercanos, degradacion en planos lejanos y perdida de estabilidad en personajes de epocas mas antiguas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Krea 2 y de su cuantizacion. El autor recomienda ejecutar el base en fp8 (krea2 turbo fp8), lo que reduce el requisito frente a fp16.
- GPU recomendadas: no disponible. El autor no especifica modelos de GPU; por el uso de fp8 se infiere preferencia por GPUs con soporte de precision reducida, pero no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible como dato explicito.
- Opciones de despliegue: libreria diffusers (declarada en el repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponible; la configuracion recomendada de 8 pasos con Krea-2-Turbo sugiere una generacion rapida, pero no se aportan tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GirlsLike-Krea2 | LoKR de identidad | Krea-2-Raw / Krea-2-Turbo | Apache 2.0 | Hugging Face (ifmylove2011) | 56.085 descargas, 192 likes; 7,2 GB |
| Adaptadores LoRA de identidad sobre Flux | LoRA de identidad | Flux.1 | Variable segun autor | Civitai / Hugging Face | El autor compara la comprension del chino de Krea 2 con la de la serie Flux, senalando mejoras pero problemas persistentes |
| Adaptadores LoRA de identidad sobre SDXL | LoRA de identidad | SDXL | Variable segun autor | Civitai / Hugging Face | Categoria equivalente en personalizacion de retratos; no se aportan datos comparativos en la informacion disponible |

No se dispone de comparativas cuantitativas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara que el modelo es un experimento de prueba con fines de investigacion estetica y prohibe explicitamente su uso para suplantacion, engano u otros fines inapropiados.
- Riesgo elevado de uso indebido por tratarse de adaptadores de identidad de personas reales; la licencia Apache 2.0 no exime de responsabilidades legales sobre derechos de imagen.
- Similitud limitada en planos lejanos y a resolucion de 1 MP; la calidad mejora al aumentar la resolucion.
- Inestabilidad en personajes de epocas mas antiguas, atribuida por el autor a la menor calidad de las imagenes de referencia.
- Deformacion facial evidente con pesos LoRA superiores a 2,0.
- Comprension del chino limitada: el autor advierte de que no debe sobreestimarse y cita errores como representar "peach" como manzana.
- El token de activacion es el nombre propio de la persona; sin el, la generacion no reproduce la identidad objetivo.
- No se documentan sesgos especificos, numero de imagenes de entrenamiento ni evaluaciones de robustez.
- Uso comercial: la licencia Apache 2.0 lo permite tecnicamente, pero las restricciones del autor y los derechos de imagen de las personas representadas deben considerarse antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ifmylove2011/girlslike-krea2
- Aplicacion de galeria (abreviaturas de nombres): https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Galeria de miniaturas: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Fuente de prompts citada por el autor (Civitai): https://civitai.com/models/2231696
