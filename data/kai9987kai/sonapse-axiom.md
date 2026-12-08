# Kai9987kai/SONAPSE-AXIOM

## Resumen

AXIOM-NANO es un artefacto de investigacion experimental publicado por Kai William Piper (Kai9987kai) bajo el identificador SONAPSE-AXIOM. No es un modelo de lenguaje en el sentido convencional, sino un especialista de instrucciones acotado a cuatro simbolos (ADD, XOR, MIN y MAX) que mapea una lectura sintetica de sensor de 16 caracteristicas a puntuaciones para cada operacion. Se distribuye junto a un runtime en Python que compone esas operaciones sobre operandos sin signo de tres bits y expone activaciones intermedias de ruta y umbral.

El paquete de referencia contiene un decodificador INT4 de 256 parametros, un contrato de circuito y un manifiesto de integridad que en conjunto ocupan 1.353 bytes. El modelo emplea el formato AXM1 v1 y la libreria sonapse-axiom, y esta pensado como material de investigacion sobre percepcion compacta y composicion fija de algoritmos, no como un sistema de proposito general.

Su relevancia es limitada y muy especifica: sirve como ejemplo reproducible de empaquetado minimo de un circuito de decision con verificacion criptografica (SHA-256) y recibos de campana, util para estudiar trazabilidad de artefactos y paridad entre implementaciones nativas y en Python. No dispone de datos publicos de rendimiento, idiomas ni casos de uso fuera del dominio sintetico declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador INT4 de circuito acotado (formato AXM1 v1) con runtime Python para enrutado y memoria asociativa |
| Parametros totales | 256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (unico formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | AXM1 v1 (.axm) con contrato JSON y manifiesto de integridad |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo de lenguaje: se describe como un decodificador INT4 de 256 parametros que actua sobre una lectura sintetica de sensor de 16 caracteristicas y produce puntuaciones para cuatro operaciones (ADD, XOR, MIN, MAX). El runtime en Python compone dichas operaciones sobre operandos sin signo de tres bits y expone activaciones intermedias de ruta y umbral. Existe ademas una politica de rejilla sintetica separada que reutiliza el decodificador y emplea planificacion software.

El entrenamiento y la evaluacion utilizan un codebook sintetico de sensores y tareas de instrucciones acotadas, segun la model card. Se publican cinco semillas piloto y diez semillas de campana completa de la misma arquitectura, con un recibo de campana piloto y otro de campana completa. No se especifican en la informacion disponible el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO; el material se limita a fixtures sinteticos declarados y a resultados de paridad entre el circuito y la implementacion nativa.

## Capacidades

- Mapeo de lecturas sinteticas de sensor de 16 caracteristicas a puntuaciones para ADD, XOR, MIN y MAX.
- Composicion de las cuatro operaciones sobre operandos sin signo de tres bits mediante el runtime Python.
- Exposicion de activaciones intermedias de ruta y umbral para inspeccion.
- Politica de rejilla sintetica separada que reutiliza el decodificador con planificacion software.
- Verificacion de integridad del paquete mediante SHA-256 y auditoria con el comando `axiom audit`.
- No se documentan capacidades de generacion de texto, codigo, matematicas generales, vision, audio, tool calling, agentes ni multilingues.

## Casos de uso

- Investigacion sobre percepcion compacta: el modelo permite estudiar como un decodificador de 256 parametros asigna puntuaciones a operaciones fijas a partir de un vector de 16 caracteristicas sinteticas.
- Estudio de composicion fija de algoritmos: el runtime compone ADD, XOR, MIN y MAX sobre operandos de tres bits, lo que sirve para analizar la paridad entre el circuito empaquetado y la implementacion nativa.
- Verificacion de integridad de artefactos: el manifiesto y los recibos de campana permiten reproducir la auditoria de un paquete de 1.353 bytes con SHA-256, util en docencia sobre trazabilidad de releases.
- Reproducibilidad de experimentos con semillas: las cinco semillas piloto y diez de campana completa permiten repetir el mismo montaje experimental y comparar resultados entre ejecuciones.
- Analisis de activaciones internas: la exposicion de rutas y umbrales intermedios facilita la inspeccion del comportamiento del decodificador en tareas acotadas.
- Prototipado de politicas de rejilla sintetica: la politica separada que reutiliza el decodificador con planificacion software sirve como banco de pruebas para estrategias de planificacion minimas.
- Formacion en empaquetado de modelos: el formato AXM1 v1 y el contrato de circuito son un ejemplo didactico de empaquetado con metadatos y verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona resultados de paridad entre circuito e implementacion nativa sobre los fixtures sinteticos declarados, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el decodificador ocupa 256 parametros en INT4 y el paquete completo 1.353 bytes.
- GPU recomendadas: no se requiere GPU; el runtime esta etiquetado para CPU.
- Cabe en cualquier GPU consumer y en CPU sin dificultad.
- Opciones de despliegue: runtime propio SONAPSE-AXIOM en Python (comando `python -m axiom audit`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la informacion proporcionada; el artefacto es un circuito de decision acotado de 256 parametros y no un modelo de lenguaje, por lo que la comparacion con LLM no seria significativa.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo cuatro operaciones sobre operandos de tres bits y un vector de 16 caracteristicas sinteticas.
- Sin datos publicos de sesgos, alucinacion o comportamiento fuera de los fixtures declarados.
- No se documentan idiomas soportados ni capacidades de texto, por lo que no es apto para tareas de lenguaje natural.
- Cero descargas y cero likes en el momento de la consulta, lo que limita la validacion externa del artefacto.
- La licencia MIT permite uso comercial, pero el alcance funcional del modelo hace inviable su uso en produccion fuera de investigacion.
- El runtime es una descarga separada desde GitHub y depende de sus propios requisitos de Python.
- La model card advierte que el enrutado, la plasticidad y la memoria asociativa se ejecutan en Python, no en el circuito empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Kai9987kai/SONAPSE-AXIOM
- Repositorio GitHub: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/96661abad9f5c8bcd3dfea6b3f3caaf2927676e8
- Exports: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/96661abad9f5c8bcd3dfea6b3f3caaf2927676e8/exports
- Dataset card: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/96661abad9f5c8bcd3dfea6b3f3caaf2927676e8/DATASET_CARD.md
- Informe cientifico: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/96661abad9f5c8bcd3dfea6b3f3caaf2927676e8/SCIENTIFIC_REPORT.md
- Recibo piloto: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/96661abad9f5c8bcd3dfea6b3f3caaf2927676e8/reports/pilot/receipt.json
- Recibo de campana completa: https://github.com/kai9987kai/SONAPSE-AXIOM/tree/96661abad9f5c8bcd3dfea6b3f3caaf2927676e8/reports/full/receipt.json
