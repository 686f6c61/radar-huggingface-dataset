# abdul15x/Internshield

## Resumen

InternShield es un ajuste fino por LoRA del modelo Qwen3-0.6B, desarrollado por el usuario abdul15x, orientado a la deteccion de anuncios falsos de practicas (internships) dirigidos a estudiantes universitarios de Pakistan. El modelo recibe el texto de una oferta de practicas y devuelve un objeto JSON estructurado con un veredicto (GENUINE, SUSPICIOUS o LIKELY_SCAM), una lista de senales de alarma, senales positivas, pasos de verificacion adaptados al mercado laboral pakistani y un resumen de una frase.

El modelo parte de la arquitectura transformer densa de Qwen3-0.6B, con aproximadamente 596 millones de parametros, y se ha entrenado mediante LoRA (r=16, alpha=16) con la herramienta Unsloth sobre 953 ejemplos, de los cuales 35 son ejemplos sinteticos especificos para Pakistan (estafas con Easypaisa, exigencias de CNIC, suplantacion de organismos oficiales). Se distribuye tambien como GGUF Q4_K_M para ejecucion local mediante Ollama, sin necesidad de GPU ni conexion a internet.

Su relevancia radica en su caracter de herramienta vertical y ligera: demuestra que un modelo de menos de 1000 millones de parametros, ajustado con pocos datos y en una unica GPU T4 de Google Colab, puede pasar de una precision de veredicto del 9,1 % a un 57,1 % en una tarea concreta de clasificacion con salida estructurada. Es un caso practico de despliegue en el borde (edge) para un problema social concreto en un contexto linguistico y geografico especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino por LoRA |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA sin cuantizar |
| Idiomas soportados | en, ur |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B, un transformer denso de la familia Qwen3. Sobre el se aplica un adaptador LoRA con rango 16 y lora_alpha 16, entrenado con Unsloth sobre una GPU Tesla T4 en Google Colab. El entrenamiento consta de 200 pasos, 3 epocas, tasa de aprendizaje 2e-4, tamano de lote 2 con acumulacion de gradiente 4, y una perdida final de entrenamiento de 1,6505. No se menciona el uso de RLHF ni DPO en la informacion disponible.

El conjunto de datos suma 953 ejemplos: 719 procedentes de agnialf/Internship-Job-Scam-Dataset, 199 filas relacionadas con practicas extraidas de victor/real-or-fake-fake-jobposting-prediction y 35 ejemplos sinteticos creados a mano especificos para Pakistan. La particion es 80 % entrenamiento, 10 % validacion y 10 % evaluacion. La innovacion principal no es arquitectonica sino de formato: el modelo se entrena para emitir exclusivamente un objeto JSON con un esquema fijo (verdict, red_flags, green_signals, verify_steps, summary), lo que facilita su integracion en pipelines automatizados.

## Capacidades

- Clasificacion de anuncios de practicas en tres categorias: GENUINE, SUSPICIOUS y LIKELY_SCAM.
- Generacion de salida estructurada en JSON con un esquema fijo y predecible.
- Deteccion de senales de alarma concretas: cobros por adelantado, exigencias de CNIC, contacto exclusivo por Gmail, suplantacion de organismos gubernamentales, contacto solo por WhatsApp.
- Identificacion de senales positivas: portal oficial, empresa conocida, estipendio realista.
- Generacion de pasos de verificacion adaptados al contexto pakistani (registro SECP, Rozee.pk, Mustakbil.com).
- Resumen en una frase en ingles sencillo.
- Capacidad conversacional y de generacion de texto heredada del modelo base Qwen3-0.6B.
- Soporte multilingue limitado a ingles y urdu.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Moderacion de portales de empleo: integrado como filtro previo en plataformas como Rozee.pk o Mustakbil.com para marcar automaticamente anuncios de practicas sospechosos antes de su publicacion, gracias a la salida JSON directamente parseable.
- Asistente para estudiantes: herramienta local en Ollama que un estudiante puede ejecutar en su propio portatil (sin GPU, ~1 GB de RAM) para pegar una oferta y recibir un veredicto y pasos de verificacion sin enviar datos a terceros.
- Extension de navegador o bot de mensajeria: el modelo puede conectarse a un bot de WhatsApp o Telegram para que los estudiantes reenvien anuncios y reciban un analisis estructurado inmediato.
- Concienciacion y educacion: generacion de ejemplos y explicaciones de senales de alarma para campanas de alfabetizacion digital en universidades pakistanies.
- Investigacion sobre fraude laboral: uso del modelo como etiquetador automatico de corpus de anuncios para estudios sobre estafas de empleo en el sur de Asia.
- Filtro en pipelines de CI/CD de datos: clasificacion masiva por lotes de anuncios recopilados por scrapers, usando la salida JSON para poblar bases de datos de anuncios verificados o descartados.
- Despliegue en entornos con conectividad limitada: al funcionar completamente en local y en CPU, es adecuado para oficinas o laboratorios con infraestructura reducida.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B base | InternShield |
|---|---|---|
| Precision de veredicto | 9,1 % | 57,1 % |
| Mejora | — | +48,1 puntos porcentuales |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta un tiempo de inferencia de aproximadamente 10 a 20 segundos por respuesta en CPU (Intel i7-8650U, 16 GB de RAM).

## Requisitos de hardware

- RAM estimada: aproximadamente 1 GB para la version GGUF Q4_K_M.
- GPU: no necesaria; la inferencia en CPU funciona segun el autor.
- Equipo de referencia probado: Intel i7-8650U con 16 GB de RAM, solo CPU.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: Ollama (documentado por el autor mediante Modelfile), llama.cpp para el GGUF, y carga del adaptador LoRA sobre Qwen3-0.6B con transformers o vLLM si se dispone de los pesos base.
- Latencia: aproximadamente 10 a 20 segundos por respuesta en CPU; no se documenta throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternShield | 596 M | no disponible | Clasificacion de estafas de practicas (JSON) | apache-2.0 | Hugging Face, GGUF/Ollama |
| Qwen3-0.6B (base) | 596 M | no disponible | Generacion de texto general | apache-2.0 | Hugging Face |
| Modelos de clasificacion de fraude genericos | no disponible | no disponible | Clasificacion binaria de ofertas falsas | variable | variable |

No se dispone de datos de benchmarks comparativos con otras alternativas especializadas en la informacion proporcionada. La comparacion mas directa y documentada es con su propio modelo base, donde InternShield mejora la precision de veredicto en 48,1 puntos porcentuales.

## Limitaciones y advertencias

- Precision de veredicto del 57,1 %: mas de un tercio de las predicciones son incorrectas, por lo que no debe usarse como unica fuente de decision en produccion.
- Entrenado sobre un conjunto de datos pequeno (953 ejemplos) y con solo 35 ejemplos sinteticos especificos para Pakistan, lo que limita la generalizacion.
- Riesgo de alucinacion en los campos de texto libre (red_flags, verify_steps, summary), ya que el modelo base es generativo y no un clasificador puro.
- Sesgo geografico y linguistico: el ajuste esta orientado al mercado laboral pakistani y a los idiomas ingles y urdu; su rendimiento en otros paises o idiomas no esta documentado.
- El contexto maximo no esta especificado; anuncios muy largos podrian truncarse.
- Posible sobreajuste a los patrones concretos del dataset (Easypaisa, CNIC, Gmail), lo que puede provocar falsos positivos en anuncios legitimos con caracteristicas superficialmente similares.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud ni asume responsabilidad por decisiones tomadas a partir de las salidas.
- No se documenta soporte de tool calling ni de agentes; el uso previsto es la clasificacion de un unico anuncio por invocacion.
- Proyecto de hackathon (Qwen Local Hackathon 2026) sin mantenimiento garantizado ni versionado posterior documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdul15x/Internshield
- Dataset principal: https://huggingface.co/datasets/agnialf/Internship-Job-Scam-Dataset
- Dataset secundario: https://huggingface.co/datasets/victor/real-or-fake-fake-jobposting-prediction
- Notebook de entrenamiento: https://colab.research.google.com/drive/1FhKXoDQUHI9i6iN722ZG-RkpfvIAKc_a?usp=sharing
- Pull request del hackathon: https://github.com/junaiddshaukat/finetune-anywhere/pull/8
- GitHub del autor: https://github.com/abdul15x
- Hugging Face del autor: https://huggingface.co/abdul15x
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
