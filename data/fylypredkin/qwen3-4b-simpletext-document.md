# fylypredkin/Qwen3-4B-SimpleText-Document

## Resumen

Qwen3-4B-SimpleText-Document es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario fylypredkin en el marco del proyecto universitario SPJ-SimpleText, vinculado a la campana CLEF SimpleText 2026. No es un modelo autonomo: el repositorio contiene unicamente los pesos del adaptador, que deben cargarse sobre el modelo base Qwen3-4B para funcionar.

El modelo resuelve una tarea muy concreta: la simplificacion de documentos biomedicos en ingles a nivel de documento completo. Se entrena sobre el corpus Cochrane-auto, que empareja resumenes cientificos con versiones en lenguaje llano, y esta pensado para transformar texto tecnico medico en redaccion accesible sin perder el contenido esencial.

Su relevancia es limitada y acotada a investigacion: el repositorio no registra descargas ni interacciones, la revision del modelo base no esta documentada y el propio autor advierte de que las salidas requieren verificacion humana. La licencia del adaptador es Apache 2.0, pero el uso queda sujeto ademas a la licencia del modelo base Qwen3-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Qwen3-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrada limitada a 1024 tokens; salida limitada a 256 tokens |
| Tipos de cuantizacion | QLoRA (cuantizacion del base durante el entrenamiento); cuantizaciones de inferencia no documentadas |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (adaptador), sujeta a la licencia del modelo base |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 8 |
| Alpha LoRA | 16 |
| Dropout LoRA | 0.05 |
| Modelo base | Qwen/Qwen3-4B (revision no registrada) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. La configuracion de ajuste fino emplea rango LoRA 8, alpha 16, dropout 0.05, learning rate 2e-4, batch size 1 con acumulacion de gradientes de 8 (batch efectivo 8), 3 epocas configuradas y semilla 42. El checkpoint seleccionado corresponde al paso 1000, elegido por perdida de validacion. Los limites de tokens son 1024 para la entrada y 256 para la salida.

El conjunto de datos es Cochrane-auto, con textos cientificos biomedicos y sus correspondientes versiones en lenguaje llano: 3967 muestras de entrenamiento, 500 de validacion y 502 de test. No se documenta el volumen total de tokens ni si hubo fases de RLHF o DPO; por la naturaleza del adaptador y la configuracion descrita, el entrenamiento es de ajuste supervisado sobre pares documento-objetivo.

## Capacidades

- Simplificacion de texto biomedico en ingles a nivel de documento, transformando redaccion cientifica en lenguaje llano.
- Generacion de texto condicionada por el formato de prompt especifico del proyecto SPJ-SimpleText.
- Trabajo sobre documentos de hasta 1024 tokens de entrada, con salidas de hasta 256 tokens.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Simplificacion de resumenes Cochrane para divulgacion: el adaptador convierte abstracts tecnicos en texto llano dirigido a pacientes o publico general, aprovechando el entrenamiento especifico sobre el corpus Cochrane-auto.
- Investigacion en procesamiento de lenguaje biomedico: sirve como linea base reproducible para experimentos de simplificacion de texto en el marco de CLEF SimpleText 2026, con metricas SARI, BLEU y BERTScore ya reportadas.
- Generacion de material educativo sanitario: a partir de un articulo medico, el modelo produce una version simplificada que puede revisarse y adaptarse para folletos o guias para pacientes.
- Preprocesado en pipelines de documentacion clinica: integrado en un flujo que simplifique notas o resumenes antes de una revision editorial humana, siempre con verificacion posterior.
- Evaluacion comparativa de adaptadores LoRA: al ser un adaptador pequeno sobre Qwen3-4B, permite estudiar el impacto de configuraciones QLoRA en tareas de reescritura controlada.
- Prototipado de asistentes de lectura accesible: combinado con el modelo base, puede alimentar demos que expliquen textos cientificos en lenguaje sencillo, con la advertencia de que las salidas no constituyen consejo medico.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de test del proyecto (escala 0-100, implementacion de evaluacion propia del proyecto):

| Metrica | Puntuacion |
|---|---:|
| SARI | 39.43 |
| BLEU | 10.45 |
| BERTScore F1 | 86.73 |

No se proporcionan comparaciones con otros modelos ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El script interactivo del proyecto requiere una GPU con CUDA; no se especifica VRAM minima.
- El modelo base Qwen3-4B en precision completa (fp16) requiere aproximadamente 8 GB de VRAM, a los que se suma el adaptador LoRA (pesos reducidos por el rango 8).
- En cuantizacion de 4 bits, el modelo base puede caber en GPUs de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060); en fp16 encaja en RTX 4070, RTX 4080, RTX 4090, A100 o H100.
- Opciones de despliegue: el proyecto usa un script propio (`interactive.py`) sobre PyTorch y PEFT; tambien seria posible cargar el adaptador con transformers + peft y servirlo con vLLM o TGI, aunque no se documenta soporte oficial.
- No se publican datos de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros adaptadores o modelos de simplificacion biomedica en la informacion proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Qwen3-4B-SimpleText-Document | adaptador sobre 4B | 1024 entrada / 256 salida | simplificacion biomedica (en) | apache-2.0 (adaptador) |
| Qwen/Qwen3-4B (base) | 4B | contexto nativo del base | generacion general | segun modelo base |
| Otros adaptadores de simplificacion | no disponible | no disponible | simplificacion de texto | no disponible |

## Limitaciones y advertencias

- El modelo puede omitir resultados numericos importantes o alterar el significado de las conclusiones cientificas.
- El texto generado puede conservar terminologia compleja o contener inexactitudes factuales.
- Esta destinado a investigacion y educacion; las salidas requieren verificacion humana y no constituyen consejo medico.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La ventana de entrada (1024 tokens) y de salida (256 tokens) limita la simplificacion a documentos cortos o fragmentos.
- No es un modelo autonomo: requiere cargar el modelo base Qwen3-4B, cuya revision no esta registrada, lo que puede afectar a la reproducibilidad.
- El uso y la redistribucion estan sujetos a la licencia del modelo base ademas de la Apache 2.0 del adaptador.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus biomedico concreto puede heredar sesgos de dominio y de estilo de ese corpus.
- El repositorio no registra descargas ni validacion externa; su madurez para produccion es baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fylypredkin/Qwen3-4B-SimpleText-Document
- Repositorio del proyecto: https://github.com/ubejtemena/SPJ-SimpleText
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
