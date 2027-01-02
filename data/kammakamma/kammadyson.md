# kammakamma/KammaDyson

## Resumen

KammaDyson (`KAMMA-TEC-01`) es un modelo de clasificación tabular desarrollado por kammakamma que identifica estrellas con exceso de radiación infrarroja compatible con una esfera de Dyson parcial. El modelo se entrenó con 136.708 estrellas reales cruzando datos fotométricos de Gaia, 2MASS y WISE, a las que se añadieron capas simuladas (shells) a temperaturas entre 100 y 700 K. El objetivo declarado es asistir en la búsqueda de tecnofirmas en el marco de SETI.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: el autor lo describe explícitamente como un modelo basado en árboles potenciados por gradiente (gradient-boosted trees) que opera sobre características tabulares. El repositorio ocupa 0,0 GB y el pipeline declarado en Hugging Face es `tabular-classification`. La relevancia actual radica en que ofrece un umbral calibrado a falsa alarma del 0,1 %, lo que permite filtrar candidatos en catálogos estelares de forma verificable y reproducible (el umbral se almacena como `m.cfg["threshold_0_1_percent_false_alarms"]`).

El modelo funciona en CPU, no contiene ficheros pickle y requiere únicamente numpy y huggingface_hub. Su licencia CC BY 4.0 permite uso comercial y redistribución con atribución. Es relevante señalar que el propio autor advierte que las esferas son simuladas: no se conoce ninguna esfera de Dyson real y las detecciones deben considerarse candidatos sujetos a inspección posterior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient-boosted trees (árboles potenciados por gradiente), clasificación tabular |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada tabular, no secuencial) |
| Tipos de cuantización | no aplica (modelo tabular sin cuantización de pesos) |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 (pesos y textos); código MIT |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB; carga vía `kamma_models.load`) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador basado en árboles potenciados por gradiente aplicado sobre magnitudes fotométricas tabulares. Las entradas son magnitudes en sistema Vega de Gaia, 2MASS y WISE (`g`, `bp`, `rp`, `j`, `h`, `ks`, `w1`, `w2`, `w3`, y `w4` opcional) junto con la paralaje en milisegundos de arco (`parallax_mas`). No se describen capas convolucionales, atención ni mecanismos secuenciales; se trata, por tanto, de un modelo puramente tabular.

El conjunto de entrenamiento y test comprende 136.708 estrellas reales cruzadas entre Gaia, 2MASS y WISE. Sobre la luz estelar se inyectaron capas esféricas simuladas con temperaturas de 100 a 700 K para generar la clase positiva (exceso infrarrojo tipo esfera de Dyson parcial). El autor reporta métricas de cobertura a falsas alarmas fijadas: al 0,1 % de falsa alarma, la cobertura es del 42 % para capas de 100 a 200 K y del 89 % para 450 a 700 K; con cobertura definida entre 3 y 10 %, la sensibilidad sube a 77–99 %; y en el rango de cobertura 10–90 %, alcanza el 96–100 %. El umbral operativo está almacenado en `m.cfg["threshold_0_1_percent_false_alarms"]`.

Fuentes de datos citadas: ESA Gaia DR3 (Gaia Collaboration, DPAC), 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF) y AllWISE (NASA/JPL-Caltech/UCLA).

## Capacidades

- Clasificación binaria tabular de estrellas: discriminación de exceso infrarrojo compatible con esfera de Dyson parcial frente a estrellas normales.
- Construcción de scores y umbrales calibrados a distintas tasas de falsa alarma (0,1 % y rangos de cobertura superiores).
- Expo de magnitudes en múltiples bandas (Gaia G/BP/RP, 2MASS J/H/Ks, WISE W1/W2/W3 y W4 opcional) más paralaje en milisegundos de arco.
- Inferencia en CPU sin dependencias pesadas (solo numpy y huggingface_hub) y sin ficheros pickle.
- Integración programática en Python mediante `kamma_models.load("KAMMA-TEC-01", folder=...)` y llamada a `predict`.
- Capacidad multilingüe: no disponible (soporte declarado en `en`).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no aplicable a un clasificador tabular).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Filtrado de catálogos estelares en pipeline astronómico: el modelo puntúa estrellas con magnitudes Gaia, 2MASS y WISE y permite aplicar el umbral de falsa alarma del 0,1 % para priorizar candidatos a inspección posterior; es adecuado porque trabaja directamente sobre columnas tabulares de catálogos públicos sin infraestructura de GPU.
- Validación de candidatos a tecnofirmas en proyectos SETI: al reportar cobertura por rango de temperatura (42 % en 100–200 K; 89 % en 450–700 K), permite comunicar explícitamente la sensibilidad del cribado antes de reobservaciones.
- Investigación sobre techos térmicos y capas parciales: su construcción a partir de capas simuladas de 100–700 K lo hace útil para estudiar cómo el secuestro de luz estelar modula el exceso en W1–W4.
- Reproducción de búsquedas en catálogos abiertos: al ser un modelo pequeño cargable en CPU y sin pickle, se integra en cuadernos reproducibles de análisis sobre Gaia DR3 + 2MASS + AllWISE.
- Discriminación entre candidatos y fuentes de confusión: el propio autor señala que el 0,1 % superior son falsas alarmas por definición, y que el polvo caliente, estrellas jóvenes y galaxias de fondo generan la misma señal; el score permite ordenar y separar estas contrapartidas para revisión humana.
- Aplicaciones pedagógicas y de divulgación: la API y el umbral documentado permiten montar demos en CPU que ilustran el sesgo de los clasificadores en búsquedas de tecnofirmas.
- Uso como componente de un sistema de alertas: integrado en scripts que ingestan muestras fotométricas limpiadas y devuelven candidatos con score para revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas por el autor son las de cobertura a falsas alarmas fijadas:

| Falsa alarma | Rango de cobertura | Cobertura (100–200 K) | Cobertura (450–700 K) |
|---|---|---|---|
| 0,1 % | 1–3 % | 42 % | 89 % |
| 0,1 % | 3–10 % | 77 % | 99 % |
| 0,1 % | 10–90 % | 96 % (límite inferior) | 100 % (límite superior) |

No se reportan datos de conjuntos estándar (MMLU, HumanEval, GSM8K ni equivalentes tabulares) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: ninguna específica; se puede ejecutar en hardware estándar por la carga en CPU.
- ¿Cabe en GPU de consumo? Sí, en la práctica basta CPU; no hay indicación de requisitos gráficos para GPU aunque haya VRAM disponible.
- Opciones de despliegue: uso directo en Python mediante `huggingface_hub.snapshot_download` + `kamma_models.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponibles.
- Conjunto de dependencias: numpy y huggingface_hub; no se utilizan ficheros pickle.
- Tamaño del repositorio: 0,0 GB.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación tabular para búsqueda de esferas de Dyson ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Las esferas son simuladas: no se conoce ninguna esfera de Dyson real; las detecciones son candidatos sujetos a verificación independiente.
- El 0,1 % superior (threshold) son falsas alarmas por definición. Polvo caliente, estrellas jóvenes y galaxias de fondo producen la misma señal y son fuentes de confusión declaradas por el autor.
- Es imprescindible usar fotometría limpia: W1 más brillante que 8,1 mag, W2 más brillante que 6,7 mag y sin flags de contaminación.
- La entrada requiere magnitudes en sistema Vega y la paralaje en milisegundos de arco; un cambio de sistema fotométrico o unidades invalida las predicciones.
- Solo idioma inglés declarado (`en`); las características tabulares no dependen del idioma, pero la documentación y los nombres de campo están en inglés.
- Licencia CC BY 4.0 para pesos y textos (permite uso comercial y redistribución con atribución), código MIT; el modelo pide citar el crédito: "Found with the help of KammaDyson v1.0 (KAMMA-TEC-01) by KammaKamma, https://github.com/KammaKamma/kamma-models".
- El autor indica que el proyecto se realizó con ayuda de IA (Claude).
- No se publican resultados de benchmarks estándar ni estimaciones de latencia; la evaluación se limita a la cobertura a falsas alarmas descrita, por lo que el rendimiento en catálogos fuera del dominio de entrenamiento no está documentado.
- No es un modelo de lenguaje: no genera texto, no admite tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaDyson
- Repositorio GitHub con todos los modelos, tests y exclusiones: https://github.com/KammaKamma/kamma-models
- Fuentes de datos citadas en la model card (no hay enlaces directos en la información disponible): ESA Gaia DR3 (Gaia Collaboration, DPAC), 2MASS (University of Massachusetts, IPAC/Caltech, NASA, NSF), AllWISE (NASA/JPL-Caltech/UCLA).
