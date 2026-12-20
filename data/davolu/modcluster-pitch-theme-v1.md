# davolu/modcluster-pitch-theme-v1

## Resumen

`davolu/modcluster-pitch-theme-v1` es un modelo de lenguaje pequeno (18,0 MB) entrenado desde cero por el autor `davolu` para el producto ModCluster Pitch Deck Studio. Su tarea es muy concreta: generar temas visuales accesibles para presentaciones e *investor pitch decks*, verificando el contraste y emparejando la paleta y la tipografia con el sector de la empresa o con los colores de marca extraidos de un logotipo subido por el usuario.

El modelo se distribuye bajo licencia Apache-2.0 y esta disenado para ejecutarse 100 % en local, en el navegador del usuario, sin llamadas a API en la nube ni limites mensuales. Esa restriccion de despliegue explica su tamano tan reducido: 18 MB de pesos, lo que permite cargarlo en un portatil o incluso en un movil.

La relevancia de esta ficha es acotada: no es un modelo de proposito general, sino un componente especializado de un producto concreto. La informacion publica disponible es muy escasa (repo de 0,0 GB, sin pipeline declarado, sin idiomas declarados y sin datos de arquitectura ni de entrenamiento), por lo que la mayoria de las especificaciones tecnicas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como *small language model* entrenado desde cero) |
| Parametros totales | no disponible (pesos de 18,0 MB en `pitch-theme-v1.bin`) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero `pitch-theme-v1.bin` de 18,0 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propietario `pitch-theme-v1.bin`; tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de un *small language model* de 18,0 MB "trained from scratch" (entrenado desde cero) y especializado en pitch decks de inversores y presentaciones estructuradas. No se especifica el tipo de arquitectura (transformer denso, MoE, SSM u otra), ni el numero de capas, dimensiones, cabezas de atencion o vocabulario.

Tampoco se publican datos sobre el corpus de entrenamiento: no hay numero de tokens, composicion del dataset, ni mencion a tecnicas de alineacion como RLHF, DPO o instruction tuning. El unico artefacto auxiliar documentado es `tokenizer.json`, descrito como "shared vocabulary file for Pitch Deck Studio", lo que sugiere que el tokenizador es compartido con el resto del producto y no especifico de este modelo.

La innovacion tecnica destacable no esta en la arquitectura sino en el objetivo de diseno: un modelo lo bastante pequeno (18 MB) como para ejecutarse integramente en el navegador sin red, con la funcion concreta de generar paletas de color con contraste verificado (accesibilidad) y emparejamiento tipografico.

## Capacidades

- Generacion de temas visuales para presentaciones: paletas de color, combinaciones tipograficas y estilos de diapositiva.
- Verificacion de contraste accesible en los temas generados, segun la model card ("contrast-verified presentation themes").
- Emparejamiento automatico de tema con el sector o industria de la empresa.
- Extraccion de colores de marca a partir de un logotipo subido por el usuario.
- Bloqueo de paleta y tipografia a los colores y fuentes personalizados del usuario.
- Ejecucion 100 % offline en navegador (escritorio y movil), sin llamadas a API en la nube.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de temas para pitch decks de inversores: el modelo produce una paleta y una combinacion tipografica coherente con el sector de la startup, lo que acelera la preparacion de la presentacion sin disenador.
- Cumplimiento de accesibilidad en presentaciones corporativas: al verificar el contraste de los temas, el modelo ayuda a producir diapositivas legibles para personas con baja vision, un requisito habitual en administraciones y grandes empresas.
- Branding automatico a partir del logotipo: el usuario sube su logo y el modelo extrae los colores dominantes para construir un tema consistente con su identidad visual, evitando configuracion manual.
- Edicion local y privada de presentaciones: al ejecutarse en el navegador sin nube, es adecuado para equipos que no pueden enviar material confidencial (financials, roadmap) a servicios externos.
- Uso en entornos con conectividad limitada: al no requerir red, funciona en portatiles y moviles en avion, ferias o instalaciones sin internet.
- Integracion en el SDK de ModCluster: el repositorio `modcluster-sdk` permite a desarrolladores incrustar la generacion de temas en sus propias herramientas de presentaciones.
- Prototipado rapido de variantes de tema: para equipos de marketing que quieren comparar varias propuestas visuales antes de fijar una, el modelo genera alternativas en local con coste cero por llamada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del fichero de pesos es de 18,0 MB, por lo que el modelo cabe holgadamente en memoria de cualquier dispositivo moderno, pero no se detalla el consumo real en ejecucion.
- GPU recomendadas: no disponible. El diseno apunta a ejecucion en CPU dentro del navegador (WebAssembly o backend equivalente, no especificado).
- Cabe en GPU de consumo: si, por tamano de pesos (18 MB) cabe en cualquier GPU de consumo, aunque el despliegue previsto es en navegador sobre CPU.
- Opciones de despliegue: navegador web (via el producto ModCluster Pitch Deck Studio); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos `pitch-theme-v1.bin` no es estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (generacion de temas visuales para presentaciones en navegador). Como referencia de orden de magnitud, los modelos de lenguaje pequenos de proposito general suelen medirse en miles de millones de parametros y cientos de MB o GB, muy por encima de los 18 MB de este modelo, pero no se dispone de datos para una comparativa cuantitativa.

## Limitaciones y advertencias

- Ambito muy restringido: el modelo esta entrenado especificamente para generar temas de presentacion en el contexto de Pitch Deck Studio; no debe esperarse de el capacidad de proposito general (texto, codigo, matematicas, etc.).
- Falta de documentacion tecnica: no se publican arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks, lo que impide evaluar su calidad de forma independiente.
- Riesgo de alucinacion: no evaluado; al ser un modelo generativo de temas, puede producir combinaciones de color o tipografia que no cumplan los criterios de contraste si se usa fuera del pipeline previsto.
- Idiomas no declarados: se desconoce si el modelo procesa instrucciones en castellano u otros idiomas.
- Formato de pesos propietario (`pitch-theme-v1.bin`): no es directamente compatible con runtimes estandar como llama.cpp, vLLM u Ollama, lo que limita su reutilizacion fuera del producto.
- Licencia Apache-2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las obligaciones de aviso de licencia al redistribuir los pesos.
- Repositorio con 0 descargas y 0 likes y creado en 2026-12-20: el proyecto es muy reciente y no hay evidencia publica de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davolu/modcluster-pitch-theme-v1
- Demo en navegador (Pitch Deck Studio): https://modcluster.com/dashboard/pitch-deck-studio
- Sitio de ModCluster: https://modcluster.com
- SDK open source: https://github.com/davolu/modcluster-sdk
