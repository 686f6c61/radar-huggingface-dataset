# ifmylove2011/girlslike-krea2

## Resumen

GirlsLike-Krea2 es un adaptador LoRA/LoKR de tipo text-to-image publicado por el usuario ifmylove2011 en Hugging Face. No se trata de un modelo base, sino de un conjunto de pesos de bajo rango que se aplican sobre los modelos Krea-2-Raw y Krea-2-Turbo de la organizacion krea. Su proposito es inyectar en el modelo base la capacidad de generar retratos de personas concretas identificadas por un nombre que actua como token disparador, es decir, funciona como un adaptador de personalizacion de identidad.

El repositorio acumula 48.486 descargas y 182 likes, lo que lo situa entre los adaptadores de personalizacion mas usados de la familia Krea-2. El autor lo presenta explicitamente como un experimento de prueba, orientado a validar su esquema de entrenamiento LoKR de rango completo sobre el modelo base cuantizado en int8, y advierte que los resultados reflejan su criterio estetico personal.

La relevancia actual del adaptador radica en que demuestra un flujo de trabajo reproducible para personalizacion de identidad sobre Krea-2, con instrucciones concretas de fuerza de LoRA, resolucion, sampler y CFG, ademas de un catalogo de disparadores documentado mediante ejemplos con prompts y flujos de trabajo incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA / LoKR (adaptador de bajo rango sobre un modelo de difusion text-to-image) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | el adaptador se entrena sobre Krea-2-Raw int8; los ejemplos usan Krea-2-Turbo en fp8 |
| Idiomas soportados | no disponible; los prompts de ejemplo son en chino e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers); tamano del repo 7,0 GB |
| Modelo base | krea/Krea-2-Raw y krea/Krea-2-Turbo |
| Fuerza de LoRA recomendada | 0,8 a 1,5 (por encima de 2,0 aparecen deformaciones faciales) |
| Resolucion de ejemplo | 960 x 1280 |

## Arquitectura y entrenamiento

El adaptador emplea una variante LoKR de rango completo, segun indica el autor, que combina descomposicion de bajo rango con una factorizacion tipo Kronecker para reducir el numero de parametros entrenables manteniendo capacidad de ajuste. El autor senala que esta configuracion equilibra generalizacion, detalle y similitud, y que resulta especialmente efectiva cuando la calidad del material de entrenamiento no es alta. El entrenamiento se realizo sobre el modelo Krea-2-Raw cuantizado en int8.

No se especifica el numero de imagenes de entrenamiento, el numero de pasos, la tasa de aprendizaje ni la composicion del dataset. Cada identidad incorpora su nombre real como token disparador, sin prefijos ni sufijos adicionales; la mayoria de disparadores son en chino y algunos en ingles, en cuyo caso el disparador aparece en la marca de agua de la imagen de ejemplo con el formato "girlslikekrea2 for xxx". No se documenta el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo por otra parte ajeno a los modelos de difusion de este tipo.

## Capacidades

- Generacion text-to-image de retratos de identidades concretas mediante un token disparador asociado a cada personaje del catalogo.
- Compatibilidad teorica con dos modelos base distintos: Krea-2-Raw y Krea-2-Turbo.
- Funcionamiento en modo turbo con 8 pasos, sampler euler con schedulers beta y beta57, y CFG igual a 1.
- Control de intensidad del adaptador entre 0,8 y 1,5 para modular similitud y fidelidad al estilo.
- Mejor seguimiento de prompts en ingles; cierta comprension de conceptos especificos en chino, aunque con limitaciones reconocidas por el autor.
- Rendimiento aceptable en planos medios y primeros planos; el parecido se degrada en planos generales y a resolucion de 1 MP, mejorando al aumentar la resolucion.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes: es un adaptador de generacion de imagenes, no un modelo de lenguaje.
- No dispone de modo thinking, vision de entrada ni procesamiento de audio.

## Casos de uso

- Generacion de retratos consistentes de un personaje para proyectos de ficcion o narrativa visual: el adaptador mantiene el parecido entre imagenes usando el disparador correspondiente y una fuerza de LoRA de 1,0, lo que permite construir un elenco coherente a lo largo de varias ilustraciones.
- Creacion de material promocional o de prototipado estetico para marcas de moda o belleza: con resolucion 960 x 1280 y el modelo Turbo en 8 pasos se obtienen renders rapidos que sirven como referencia visual antes de una sesion fotografica real.
- Pruebas de concepto en estudios de diseno grafico: el flujo de trabajo con euler + beta57 y CFG 1 permite iterar rapidamente sobre variaciones de encuadre y vestuario sin reentrenar el adaptador.
- Investigacion sobre personalizacion de identidad en modelos de difusion: el esquema LoKR de rango completo documentado por el autor sirve como referencia reproducible para comparar estrategias de bajo rango sobre Krea-2.
- Generacion de avatares o ilustraciones de perfil para comunidades y foros: los planos medios y primeros planos son el punto fuerte del adaptador, adecuados para formatos cuadrados o verticales de red social.
- Educacion y divulgacion sobre IA generativa: el repositorio incluye prompts y flujos de trabajo en las imagenes de ejemplo, lo que facilita demostraciones practicas de como funciona un LoRA de personaje sobre un modelo base moderno.
- Prototipado de personajes para videojuegos o animacion: combinado con el modelo Turbo para iteracion rapida y con el modelo Raw para render final de mayor calidad, permite explorar variantes de un mismo personaje antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 7,0 GB en el repositorio, pero la VRAM necesaria la determina el modelo base Krea-2, no el LoRA.
- Los ejemplos del autor se generaron con Krea-2-Turbo en fp8 a 960 x 1280, una configuracion que reduce los requisitos de memoria frente al modelo en precision completa.
- GPU recomendadas: no disponible de forma explicita; por el tamano del repo del adaptador y el uso de fp8, se requiere una GPU con al menos 16-24 GB de VRAM para el modelo base en fp8, aunque este dato no lo confirma el autor.
- No se confirma si cabe en GPU de consumo; el uso de fp8 en los ejemplos sugiere que tarjetas como la RTX 4090 podrian ser suficientes, pero es una inferencia no verificada.
- Opciones de despliegue: la libreria indicada es diffusers, por lo que el flujo natural es cargar el modelo base con `DiffusionPipeline` y aplicar el LoRA con `load_lora_weights`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: no disponibles; en modo turbo con 8 pasos la generacion es sensiblemente mas rapida que con el modelo Raw, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Modelo base | Licencia | Contexto / resolucion | Disponibilidad |
|---|---|---|---|---|---|
| GirlsLike-Krea2 | LoRA/LoKR de identidad | Krea-2-Raw / Krea-2-Turbo | apache-2.0 | 960 x 1280 en ejemplos | Hugging Face, 48.486 descargas |
| Krea-2-Raw | Modelo base text-to-image | no aplica | no disponible en la informacion | no disponible | Hugging Face (krea/Krea-2-Raw) |
| Krea-2-Turbo | Modelo base text-to-image destilado | no aplica | no disponible en la informacion | no disponible | Hugging Face (krea/Krea-2-Turbo) |

No se dispone de datos de benchmarks ni de otros adaptadores de identidad comparables en la informacion proporcionada, por lo que la comparacion se limita a los modelos base sobre los que opera.

## Limitaciones y advertencias

- El autor declara que el adaptador es un experimento de prueba y que los resultados reflejan unicamente su criterio estetico y su esquema de entrenamiento.
- Riesgo de uso indebido: la model card prohibe explicitamente emplear el modelo para suplantacion de identidad, engano u otros fines inapropiados. Al tratarse de retratos de personas identificadas por su nombre, existe un riesgo evidente de deepfake y de vulneracion de derechos de imagen.
- Similitud limitada en planos generales y a resolucion de 1 MP; el parecido mejora al aumentar la resolucion, pero no se garantiza en todos los encuadres.
- Con fuerza de LoRA superior a 2,0 aparecen deformaciones faciales evidentes.
- El modelo base Krea-2 tiene dificultades con el chino: el autor senala que tiende a dibujar una manzana cuando se le pide un melocoton en chino, un problema heredado de la familia Flux. El seguimiento de prompts es mejor en ingles.
- No se documentan sesgos demograficos especificos del adaptador, pero al estar entrenado sobre retratos de personas concretas puede reproducir sesgos esteticos y de representacion del dataset original, cuyo contenido no se detalla.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales plausibles pero incorrectos cuando el disparador no se reconoce o la fuerza del LoRA es baja.
- La licencia apache-2.0 del adaptador no exime del cumplimiento de las condiciones de uso de los modelos base Krea-2 ni de la normativa sobre proteccion de datos y derechos de imagen en el uso comercial.
- El repositorio no incluye informacion sobre los idiomas soportados ni sobre el origen y consentimiento de las personas representadas en el entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ifmylove2011/girlslike-krea2
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Galeria de abreviaturas y nombres reales del sistema girlslike: https://huggingface.co/spaces/ifmylove2011/girlslike_lora_gallery/blob/main/app.py
- Fuente de prompts citada por el autor (Civitai): https://civitai.com/models/2231696
