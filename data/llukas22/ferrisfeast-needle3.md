# LLukas22/ferrisfeast-needle3

## Resumen

FerrisFeast Needle 3 es un ajuste fino mediante LoRA de Cactus-Compute/needle3 orientado a la extraccion de llamadas a herramientas (tool calling) a partir de frases en aleman que mencionan entre uno y cuatro alimentos, por ejemplo "200 g Skyr und 2 TL Honig". El modelo transforma esa entrada en llamadas estructuradas a una herramienta de busqueda de alimentos o, si no detecta ningun alimento, en la herramienta `no_food`. Lo desarrolla LLukas22 y se publica con licencia Apache 2.0.

Su relevancia practica radica en que esta disenado para ejecutarse en el navegador mediante el motor WebAssembly de Cactus, con un artefacto fusionado de 63 MB (`needle3.cact`) y exportacion W4A8, lo que permite registro dietetico on-device sin enviar texto a servidores externos. El adaptador LoRA tiene rango 16 y alpha 32, y los pesos vienen de un modelo base de Cactus-Compute del que no se detallan parametros en la informacion disponible.

El repositorio ocupa 0,3 GB e incluye el modelo fusionado, el adaptador `needle3_ferrisfeast_lora.safetensors` y las definiciones `tools.json` necesarias para la inferencia. La evaluacion del autor reporta 136/146 aciertos en el conjunto limpio `de + proposed` y 593/708 en el conjunto de prueba generado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Cactus-Compute/needle3; detalles de capas y atencion no disponibles) |
| Parametros totales | no disponible (artefacto fusionado de 63 MB, 60,50 MiB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa batching por buckets de 512 y 640 tokens) |
| Tipos de cuantizacion | W4A8 en la exportacion `cactus-compute` 4.4.1; cuantizacion previa de pesos congelados durante el entrenamiento |
| Idiomas soportados | aleman (de); se evaluan entradas en ingles y dialecto resueltas de forma deterministica por la aplicacion |
| Licencia | Apache 2.0 |
| Formato de pesos | `needle3.cact` (motor Cactus), `needle3_ferrisfeast_lora.safetensors` (adaptador LoRA) y `tools.json` |

## Arquitectura y entrenamiento

El modelo parte de Cactus-Compute/needle3 y aplica un adaptador LoRA de rango 16 y alpha 32 que se fusiona y reexporta con `cactus-compute` 4.4.1 en formato W4A8. El artefacto resultante se ejecuta en el motor nativo de Cactus, incluida su variante WebAssembly para navegador. La exportacion carece de cabeza de confianza, de modo que el campo `confidence` devuelve `null`. El conjunto de herramientas debe pasarse exactamente como aparece en `tools.json`.

El entrenamiento emplea 17.041 frases (340 reservadas para validacion), 3 epocas, tamano de lote 16, tasa de aprendizaje 2e-4, computo BF16 con cuDNN FlashAttention, pesos congelados pre-cuantizados y batching por longitud en dos buckets (512 y 640). La ejecucion completa tardo 25 minutos y 56 segundos en una RTX 3090; la perdida de validacion fue 0,0166 en la epoca 1 y 0,0127 en las epocas 2 y 3, conservandose la tercera. No se usaron datos de usuarios. Las frases sin alimentos incluyen peticiones de asistente de voz procedentes de la parte alemana de MASSIVE 1.1 de Amazon (CC BY 4.0). El modelo no genera numeros que no aparezcan literalmente en la entrada.

## Capacidades

- Generacion de llamadas a herramientas de busqueda de alimentos a partir de texto en aleman con entre una y cuatro referencias alimentarias.
- Emision de la herramienta `no_food` cuando no se identifica ningun alimento en la frase.
- Extraccion de cantidades y unidades (gramos, mililitros, cucharadas, piezas) asociadas a cada alimento, segun el esquema de `tools.json`.
- Integracion en inferencia on-device mediante el motor Cactus y su runtime WebAssembly para navegador.
- Gestion de entradas conversacionales largas y ruidosas: frases divagatorias, errores de transcripcion automatica, palabras erroneas, dialecto aleman y terminos en ingles (evaluados con coincidencia literal de fragmentos).
- Normalizacion de ortografia canonica, dialectos y mapeo ingles-aleman delegada de forma deterministica a la busqueda BLS en Rust de la aplicacion (`src/basics.rs` y `src/food_variants.tsv`).
- No dispone de capacidades de vision, audio ni generacion de texto libre fuera del esquema de herramientas.

## Casos de uso

- Registro dietetico en navegador: el modelo convierte una frase hablada o escrita como "200 g Skyr und 2 TL Honig" en llamadas de busqueda de alimentos ejecutadas en el cliente con WASM, evitando enviar datos de salud a servidores externos.
- Aplicacion movil o web de conteo calorico: la salida estructurada con alimento, cantidad y unidad alimenta directamente una base de datos nutricional mediante la busqueda BLS de la propia aplicacion.
- Integracion con asistentes de voz en aleman: tras la transcripcion (ASR), el modelo extrae los alimentos de frases conversacionales o con errores de reconocimiento, con una resolucion de variantes gestionada por la capa Rust.
- Diarios de comidas multi-turno: al soportar entre uno y cuatro alimentos por frase y frases divagatorias, permite procesar mensajes naturales de un chat de seguimiento nutricional.
- Filtrado de peticiones sin comida: la herramienta `no_food` descarta peticiones de asistente de voz o conversacion general antes de invocar la busqueda de alimentos, reduciendo falsos positivos.
- Demo o producto sin backend de inferencia: el artefacto de 63 MB y la exportacion W4A8 permiten desplegar la funcionalidad completa en el navegador sin GPU ni servicio remoto.
- Prototipado de pipelines de tool calling en aleman: `tools.json` y el adaptador LoRA permiten reentrenar o extender el esquema con nuevos dominios y evaluar con el arnes `evaluate.py --suite all`.

## Benchmarks y rendimiento

Resultados reportados por el autor con `evaluate.py --suite all` (motor nativo, coincidencia exacta de llamada, nombre, cantidad y unidad):

| Conjunto | v3 | v4 (literal) |
|---|---|---|
| `de`: unidades | 16/18 | 16/18 |
| `de`: un alimento | 17/18 | 17/18 |
| `de`: varios alimentos | 16/17 | 17/17 |
| `de`: sin alimento | 43/45 | 43/45 |
| `proposed`: natural | 16/20 | 17/20 |
| `proposed`: requiere cambio en la app | 8/8 | 8/8 |
| `proposed`: sin alimento | 18/20 | 18/20 |
| Total `de + proposed` | 134/146 | 136/146 |
| `noisy`: fraseo divagatorio | 5/12 | 6/12 |
| `noisy`: palabras erroneas / STT (fragmento literal) | 14/15 | 12/15 |
| `noisy`: ingles y dialecto (fragmento literal) | 12/12 | 11/12 |
| `noisy`: extranos y no vistos | 5/8 | 5/8 |
| `noisy`: sin alimento divagatorio | 7/10 | 8/10 |
| Total `noisy` | 43/57 | 42/57 |
| `generated`: un alimento | 163/211 | 167/211 |
| `generated`: varios alimentos | 269/320 | 271/320 |
| `generated`: sin alimento | 135/177 | 155/177 |
| Total `generated` (708 filas reservadas) | 567/708 | 593/708 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Artefacto fusionado de 63 MB (60,50 MiB) en W4A8: la huella de memoria es lo bastante reducida para ejecutarse en dispositivos de gama baja y en el navegador mediante WebAssembly, aunque no se publica una cifra explicita de VRAM.
- Inferencia en CPU y en navegador gracias al runtime Cactus WASM; no requiere GPU para el despliegue previsto.
- Entrenamiento del LoRA: factible en una RTX 3090 (25 min 56 s con 17.041 frases, 3 epocas, batch 16 y BF16 con cuDNN FlashAttention).
- Opciones de despliegue: motor `cactus-compute` (nativo y WebAssembly). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FerrisFeast Needle 3 | no disponible (63 MB fusionado) | no disponible (buckets 512/640) | Tool calling de alimentos en aleman, on-device | Apache 2.0 | Hugging Face, motor Cactus |
| Cactus-Compute/needle3 (base) | no disponible | no disponible | Modelo base de Cactus para tool calling | no disponible | Hugging Face |
| Otros modelos de tool calling multilingues | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Las cucharadas soperas individuales ("ein EL Leinöl", "ein Esslöffel Tahini") pueden devolverse como pieza o cucharadita.
- Errores ortograficos muy cortos sin contexto ("ich hatte 1 bratwushed") o nombres de platos raros ("Königsberger Klopse") pueden activar `no_food`.
- En frases largas y divagatorias puede emitirse una palabra no alimentaria adicional ("spazieren", "griechen", "gegessen") junto a los alimentos reales.
- Alimentos que se quieren comprar o cocinar mas tarde pueden registrarse como consumidos ("wir müssen noch Milch und Eier kaufen").
- Los fragmentos de alimentos se extraen literalmente; la ortografia canonica, el dialecto y el mapeo ingles-aleman dependen de la busqueda BLS en Rust de la aplicacion (`src/food_variants.tsv` y `src/basics.rs`).
- Los numeros en palabras deben convertirse a digitos y kg/l a g/ml antes de la entrada; el motor suprime numeros que no aparecen literalmente en el texto.
- La exportacion no incluye cabeza de confianza: `confidence` es `null`, por lo que no hay puntuacion de seguridad por llamada.
- Cobertura limitada al aleman como idioma de entrada; el procesamiento de ingles y dialecto es una heuristica de la aplicacion, no del modelo.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las obligaciones de atribucion y avisos; el uso de MASSIVE 1.1 (CC BY 4.0) requiere atribucion a Amazon.
- El modelo no es un asistente generativo general: fuera del esquema de `tools.json` no debe esperarse texto libre fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LLukas22/ferrisfeast-needle3
- Modelo base: https://huggingface.co/Cactus-Compute/needle3
- Conjunto de datos: https://huggingface.co/datasets/LLukas22/ferrisfeast-needle3-data
- MASSIVE 1.1 (Amazon, CC BY 4.0): https://github.com/alexa/massive
