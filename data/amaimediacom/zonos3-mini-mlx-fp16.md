# AMAImediacom/ZONOS3-Mini-MLX-fp16

## Resumen

ZONOS3-Mini es un modelo de texto a voz (TTS) de codigo abierto desarrollado por Zyphra, publicado originalmente el 23 de diciembre de 2026. Esta ficha corresponde a la conversion a MLX en precision fp16 realizada por el usuario AMAImediacom, orientada a ejecucion en Apple Silicon. El modelo destaca por ofrecer sintesis de voz natural y clonacion de voz de alta fidelidad con solo 100 millones de parametros activos, lo que permite inferencia en tiempo real en telefonos, portatiles y directamente en el navegador mediante WebGPU.

La relevancia de ZONOS3-Mini radica en su combinacion de tamano reducido, licencia Apache 2.0 y soporte para 43 idiomas, incluyendo castellano, catalan no listado pero si una amplia cobertura europea y asiatica. Ademas de la clonacion de voz a partir de una muestra de audio, permite disenar personajes controlando edad, acento y textura vocal, y modular emocion, ritmo y entonacion a nivel de palabra individual.

La arquitectura concreta no se detalla en la informacion disponible, aunque el modelo se enmarca en la familia ZONOS de Zyphra, con pesos en formato safetensors y una variante GGUF referenciada en las etiquetas. El repositorio ocupa 8,5 GB y los metadatos del Hub indican 4.266.318.890 parametros totales en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia ZONOS de Zyphra; transformer segun la nomenclatura habitual de la familia, sin confirmar en la informacion disponible) |
| Parametros totales | 4.266.318.890 (metadatos del Hub); 100 millones activos segun la model card |
| Parametros activos | 100 millones (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (etiqueta del repositorio); fp16 (variante MLX de esta ficha) |
| Idiomas soportados | 43 idiomas: en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX fp16); GGUF referenciado en etiquetas |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo ni los detalles del proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card describe ZONOS3-Mini como un modelo de sintesis de voz compacto con 100 millones de parametros activos, capaz de ejecutarse en tiempo real en dispositivos de consumo. El repositorio de esta ficha es una conversion a MLX en fp16 del modelo original de Zyphra, publicada por AMAImediacom como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform.

Entre las capacidades tecnicas destacables descritas en la model card figuran la clonacion de voz a partir de una muestra de audio sin necesidad de transcripcion, el diseno de voces mediante control de edad, acento y textura vocal, y la modulacion de emocion, ritmo y entrega a nivel de palabra individual. El modelo se integra con SGLang-Omni para servir un endpoint compatible con OpenAI (`/v1/audio/speech`) con streaming de audio a 44,1 kHz y clonacion de voz desde un clip de referencia.

## Capacidades

- Sintesis de voz (texto a voz) natural y fiable en 43 idiomas.
- Clonacion de voz de alta fidelidad a partir de una muestra de audio, sin requerir transcripcion del clip.
- Diseno de voces sinteticas controlando edad, acento y textura vocal.
- Control de emocion, ritmo y entrega a nivel de palabra individual.
- Ejecucion en tiempo real en telefonos, portatiles y navegador (WebGPU).
- Inferencia local en GPU del usuario mediante el playground web de Zyphra.
- Servicio mediante API compatible con OpenAI a traves de SGLang-Omni, con soporte de streaming PCM a 44,1 kHz.
- Acceso gestionado a traves de Zyphra Cloud.
- Soporte multilingue amplio: 43 idiomas de Europa, Oriente Medio, Asia Oriental, Sudeste Asiatico y Asia del Sur.

## Casos de uso

- Doblaje automatizado multilingue: el modelo se integra en la plataforma NOESIS de AMAImedia para doblar contenido audiovisual a 43 idiomas, reutilizando la voz del actor original mediante clonacion a partir de una muestra de audio.
- Asistentes de voz en dispositivos moviles: con 100 millones de parametros activos y ejecucion en tiempo real en telefonos, permite sintesis local sin depender de la nube, reduciendo latencia y preservando la privacidad.
- Audiolibros y narracion: el control de emocion, ritmo y entonacion a nivel de palabra permite adaptar la interpretacion a dialogos, narracion y cambios de tono dentro de un mismo texto.
- Personajes de videojuegos: el diseno de voces por edad, acento y textura vocal, junto con la clonacion, facilita generar voces consistentes para personajes sin grabar a actores para cada linea.
- Accesibilidad y lectura en voz alta: la cobertura de 43 idiomas y la ejecucion en navegador mediante WebGPU permiten ofrecer lectura de contenido web en la voz preferida del usuario sin instalacion.
- Prototipado rapido de interfaces conversacionales: el endpoint compatible con OpenAI de SGLang-Omni permite sustituir servicios TTS comerciales en desarrollo con un servidor local.
- Localizacion de contenidos educativos: la sintesis multilingue con clonacion de voz permite mantener la identidad vocal del instructor en versiones en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la entrada de blog de Zyphra para detalles, muestras y evaluaciones, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.266.318.890 parametros en fp16, el peso completo ronda los 8,5 GB en memoria; la model card indica 100 millones de parametros activos, lo que sugiere un coste de computo mucho menor que el de los pesos almacenados.
- GPU recomendadas: no disponible. La model card menciona ejecucion en telefonos, portatiles y navegador mediante WebGPU, y servicio en GPU NVIDIA a traves de SGLang-Omni.
- Ejecucion en GPU de consumo: si, segun la model card, en telefonos y portatiles; esta variante MLX fp16 esta orientada a Apple Silicon.
- Opciones de despliegue: SGLang-Omni (servidor compatible con OpenAI), playground web de Zyphra con WebGPU, Zyphra Cloud, y formatos MLX y GGUF para ejecucion local.
- Latencia y throughput estimados: no disponibles. La model card afirma ejecucion en tiempo real en telefonos y portatiles, sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la informacion proporcionada para establecer una comparativa cuantitativa con modelos alternativos de TTS. La informacion disponible no identifica modelos comparables con sus especificaciones.

## Limitaciones y advertencias

- La arquitectura interna y los datos de entrenamiento no estan documentados en la informacion disponible, lo que dificulta evaluar sesgos y comportamiento fuera de dominio.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que el rendimiento objetivo no puede verificarse cuantitativamente.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; la licencia Apache 2.0 no impone restricciones especificas de uso etico, por lo que la responsabilidad recae en el implementador.
- La longitud de contexto no esta especificada, lo que limita planificar sintesis de textos muy largos en una sola pasada.
- Los metadatos del Hub indican 4.266.318.890 parametros totales mientras la model card cita 100 millones de parametros activos; la discrepancia debe tenerse en cuenta al planificar recursos.
- Esta ficha corresponde a una conversion MLX fp16 de terceros (AMAImediacom), no al repositorio oficial de Zyphra; conviene verificar equivalencia funcional con los pesos originales.
- La model card incluye un aviso de donaciones y detalles de hardware del autor de la conversion; no afecta al modelo pero conviene desvincularlo de la evaluacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/ZONOS3-Mini-MLX-fp16
- Repositorio oficial del modelo (referenciado en la model card): https://huggingface.co/Zyphra/ZONOS3-Mini
- Paper arXiv: https://arxiv.org/abs/2611.16525
- GitHub ZONOS3-Mini: https://github.com/Zyphra/ZONOS3-Mini
- Discord de Zyphra: https://discord.gg/gTW9JwST8q
- Blog de Zyphra: https://www.zyphra.com/our-work/zonos3-mini
- Zyphra Cloud: https://cloud.zyphra.com/models/zyphra/ZONOS3-Mini
- Playground web (Voice Studio): https://zyphra.com/zonos3-mini/localplayground#cast
- Playground Lite: https://zyphra.com/zonos3-mini/localplayground/lite
- SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Organizacion AMAImedia: https://www.amaimedia.com
