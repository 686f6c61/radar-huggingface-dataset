# mradermacher/swarai-GGUF

## Resumen

swarai es un modelo de texto a voz (text-to-speech) desarrollado originalmente por el usuario neuqi-com y distribuido en formato GGUF por mradermacher. Se trata de un modelo de aproximadamente 602 millones de parametros construido sobre la arquitectura Qwen3-TTS, disenado para sintetizar voz en indonesio e ingles. Su relevancia actual radica en que ofrece capacidades de sintesis de voz en un tamano compacto que puede ejecutarse en hardware de consumo, algo poco habitual en el ecosistema de TTS de calidad.

El modelo base (neugi-com/swarai) se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas. La version GGUF que nos ocupa facilita el despliegue en entornos locales mediante llama.cpp y herramientas compatibles, con un abanico amplio de cuantizaciones que van desde Q2_K (0,3 GB) hasta f16 (1,3 GB). El repositorio incluye ademas ficheros mmproj (proyeccion multimodal) que sugieren capacidades de condicionamiento multimodal en el pipeline de sintesis.

Con 1307 descargas en el momento de la consulta, se posiciona como una opcion practica para desarrolladores que necesitan TTS bilingue (indonesio/ingles) sin depender de servicios en la nube. La ausencia de resultados de benchmarks publicados y de una model card detallada en el repositorio de cuantizacion limita la evaluacion objetiva de su calidad frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (transformer para sintesis de voz), segun tags del autor |
| Parametros totales | 602.341.376 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible indica que swarai se basa en Qwen3-TTS, la familia de modelos de sintesis de voz de Alibaba asociada a Qwen3. Se trata por tanto de una arquitectura transformer adaptada a la generacion de audio, con 602 millones de parametros totales. El repositorio incluye ficheros mmproj (proyeccion multimodal) tanto en Q8_0 como en f16, lo que apunta a un componente de condicionamiento multimodal dentro del pipeline de sintesis, presumiblemente para alinear representaciones de texto y audio.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card del repositorio GGUF es una plantilla generica de mradermacher que no aporta detalles sobre el entrenamiento del modelo base.

## Capacidades

- Sintesis de voz (text-to-speech) en indonesio e ingles.
- Generacion de audio condicionada por texto, con soporte de proyeccion multimodal (ficheros mmproj).
- Capacidad bilingue limitada a los dos idiomas declarados (id, en).
- Compatibilidad con el ecosistema GGUF, lo que permite inferencia local mediante llama.cpp y derivados.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, capacidades ajenas al proposito de un modelo TTS.
- No se documentan capacidades de vision, audio de entrada ni modo thinking.

## Casos de uso

- Generacion de voces para asistentes conversacionales en indonesio: el modelo puede sintetizar respuestas habladas en tiempo real gracias a su tamano compacto (0,3-0,7 GB en cuantizaciones habituales), lo que permite ejecutarlo en servidores modestos o incluso en dispositivos de borde.
- Doblaje y localizacion de contenido al indonesio: util para convertir guiones de texto en audio para videos, cursos o audiolibros dirigidos al mercado indonesio, aprovechando el soporte nativo del idioma.
- Accesibilidad: conversion de texto a voz para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual, con la ventaja de funcionar de forma local y sin dependencia de APIs externas.
- Prototipado rapido de interfaces de voz: desarrolladores que necesitan un TTS bilingue para validar productos de voz (IVR, chatbots telefonicos) antes de invertir en soluciones comerciales.
- Generacion de audio para videojuegos y aplicaciones interactivas: sintesis de dialogos de personajes no jugadores en ingles e indonesio, con cuantizaciones ligeras que caben en GPU de consumo.
- Investigacion en TTS: el modelo sirve como base para experimentos de ajuste fino o comparacion de tecnicas de sintesis, al estar disponible en formato abierto y con licencia permisiva.
- Sistemas embebidos y edge computing: la cuantizacion Q2_K (0,3 GB) permite desplegar sintesis de voz en dispositivos con recursos limitados donde un modelo TTS de mayor tamano no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en Q4_K_M, 0,7 GB en Q8_0 y 1,3 GB en f16 (los tamanos de fichero GGUF son una aproximacion razonable del consumo de memoria, aunque el runtime anade overhead).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las cuantizaciones ligeras; RTX 3060, RTX 4060 o superiores para mayor comodidad; A100/H100 no son necesarias dado el reducido tamano del modelo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna e incluso muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, llama-cpp-python, servidores compatibles con la API de llama.cpp); el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| swarai (este modelo) | 602 M | id, en | Apache 2.0 | GGUF, safetensors | TTS bilingue, cuantizaciones multiples |
| Qwen3-TTS (familia base) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia segun tags |
| Alternativas TTS open source (p. ej. Piper, Coqui) | variable | variable | variable | variable | No se dispone de datos comparativos verificados en la informacion |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Solo soporta indonesio e ingles; no hay evidencia de capacidad multilingue mas alla de estos dos idiomas.
- No se han publicado benchmarks ni evaluaciones de calidad de sintesis (MOS, inteligibilidad, naturalidad), por lo que la calidad real es desconocida.
- Riesgo de artefactos y alucinaciones acusticas inherente a los modelos TTS, especialmente en cuantizaciones agresivas (Q2_K, Q3_K_S).
- La model card del repositorio GGUF es generica y no documenta sesgos, limitaciones ni condiciones de uso recomendadas.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base (neugi-com/swarai) y de los datos de entrenamiento originales.
- El contexto maximo no esta documentado, lo que dificulta planificar sintesis de textos largos sin fragmentacion manual.
- La ausencia de likes y la escasez de documentacion sugieren un modelo poco validado por la comunidad; se recomienda evaluacion propia antes de produccion.
- Los ficheros mmproj indican dependencia de componentes multimodales que deben cargarse junto al modelo principal para un funcionamiento correcto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/swarai-GGUF
- Modelo base: https://huggingface.co/neugi-com/swarai
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#swarai-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
